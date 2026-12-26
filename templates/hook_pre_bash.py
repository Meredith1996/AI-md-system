"""指令送出前攔截（PreToolUse）。

放在 tools/hooks/，照 settings.json 掛上。測試：python hook_pre_bash.py --selftest

加一條規則＝寫一個函式，放進 RULES，並在 CASES 加「該擋」和「不該擋」各至少一個。
攔截自己壞掉時一律放行：真正不能漏的，要在 commit 前再查一次。
"""
import json
import re
import sys

for stream in (sys.stdin, sys.stdout):  # Windows 主控台預設不是 UTF-8
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def rule_pipe_hides_exit_code(cmd):
    """檢查接了 | head 或 | tail，結束碼會變成 head / tail 的。"""
    # 檢查與 | 之間不能跨過 ; & 或換行，跨過就是兩個獨立的指令
    if re.search(r"\w*(guard|check|drill)\w*\.py\b[^;&|\n]*\|\s*(head|tail)\b", cmd):
        return "結束碼會是 head/tail 的，檢查紅了也看不出來。改成先寫進檔案：cmd > out.txt 2>&1; echo $?"


def rule_migration_needs_target(cmd):
    """資料庫遷移沒說要動哪個資料庫。範例用 alembic 和 DB_TARGET，換成你的。"""
    if re.search(r"(^|[;&|]\s*)(python -m )?alembic\s+(upgrade|downgrade)\b", cmd, re.M):
        return "沒有指定要動哪個資料庫，可能會動到別的環境。改成：DB_TARGET=<環境> alembic upgrade head"


RULES = [rule_pipe_hides_exit_code, rule_migration_needs_target]

CASES = [  # (指令, 該不該擋)
    ("python tools/link_check.py | tail -5", True),
    ("alembic upgrade head", True),
    ("cd api && alembic upgrade head", True),
    ("python tools/link_check.py > out.txt; tail -5 out.txt", False),
    ("ls | head -5", False),
    ("DB_TARGET=local alembic upgrade head", False),
    ("cat <<'EOF' > note.md\nalembic upgrade head\nEOF", False),
]


def strip_heredocs(cmd):
    """拿掉 heredoc 的內容。那是資料，不是指令；不拿掉會擋到正在說明規則的文件。"""
    out, end = [], None
    for line in cmd.splitlines():
        if end is not None:
            if line.strip() == end:
                end = None
            continue
        out.append(line)
        m = re.search(r"<<-?\s*['\"]?([A-Za-z_]\w*)", line)
        if m:
            end = m.group(1)
    return "\n".join(out)


def check(cmd):
    cmd = strip_heredocs(cmd)
    for rule in RULES:
        reason = rule(cmd)
        if reason:
            return f"[{rule.__name__}] {reason}"
    return None


def selftest():
    wrong = [c for c, should in CASES if bool(check(c)) != should]
    for c in wrong:
        print(f"  不符預期：{c!r} → {check(c)}")
    passes = sum(not should for _, should in CASES)
    print(f"{'失敗' if wrong else '通過'}：{len(CASES)} 個案例，其中 {passes} 個是不該擋的；不符 {len(wrong)}")
    return 1 if wrong or not passes else 0


def main():
    data = json.loads(sys.stdin.read() or "{}")
    reason = check((data.get("tool_input") or {}).get("command") or "")
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }}))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    try:
        main()
    except Exception as e:
        print(f"攔截自己出錯，已放行：{e!r}", file=sys.stderr)
