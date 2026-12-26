"""檔案寫入後檢查（PostToolUse）。

放在 tools/hooks/，照 settings.json 掛上。測試：python hook_post_edit.py --selftest

BLOCK：這次寫入本身就是錯的，現在就能確定。例如語法錯。
NOTE ：需要做，但現在還不能確定有沒有做。例如「改了這邊，記得改另一邊」。
       兩步之間本來就會不一致，擋下來就是誤擋。
"""
import json
import pathlib
import sys
import tempfile

for stream in (sys.stdin, sys.stdout):  # Windows 主控台預設不是 UTF-8
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def block_syntax(path):
    """語法錯。前端檔案可以在這裡加上你的檢查指令。"""
    try:
        text = path.read_text(encoding="utf-8-sig")
        if path.suffix == ".py":
            compile(text, str(path), "exec")
        elif path.suffix == ".json":
            json.loads(text)
    except (SyntaxError, ValueError) as e:
        return f"{path.name} 語法或編碼錯誤：{e}"


# 改到左邊的路徑片段，就提醒右邊那句。換成你專案裡成對的東西。
PAIRS = {
    "/web/": "改到網頁端，檢查手機端要不要一起改。",
    "/task/": "別的對話可能正在寫同一個檔。寫完搜尋一次剛寫的字，確認還在。",
    "/tools/": "改到檢查或攔截，記得重跑它的演練。",
}


def note_pairs(path):
    p = path.as_posix()
    return "\n".join(msg for part, msg in PAIRS.items() if part in p) or None


def check(path):
    """回傳 (動作, 訊息)。"""
    if not path.is_file():
        return None, None
    reason = block_syntax(path)
    if reason:
        return "block", reason
    note = note_pairs(path)
    return ("note", note) if note else (None, None)


def selftest():
    cases = [
        ("a.py", "def f(:\n", "block"),
        ("a.json", '{"a": }', "block"),
        ("web/page.txt", "x", "note"),
        ("ok.py", "x = 1\n", None),
        ("ok.json", '{"a": 1}', None),
        ("readme.md", "def f(:", None),
    ]
    wrong = 0
    with tempfile.TemporaryDirectory() as d:
        for name, text, want in cases:
            p = pathlib.Path(d, name)
            p.parent.mkdir(exist_ok=True)
            p.write_text(text, encoding="utf-8")
            got = check(p)[0]
            if got != want:
                wrong += 1
                print(f"  不符預期：{name} 應為 {want}，得到 {got}")
    passes = sum(want is None for *_, want in cases)
    print(f"{'失敗' if wrong else '通過'}：{len(cases)} 個案例，其中 {passes} 個是不該有反應的；不符 {wrong}")
    return 1 if wrong else 0


def main():
    data = json.loads(sys.stdin.read() or "{}")
    name = (data.get("tool_input") or {}).get("file_path")
    action, msg = check(pathlib.Path(name)) if name else (None, None)
    if action == "block":
        print(json.dumps({"decision": "block", "reason": msg}))
    elif action == "note":
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PostToolUse", "additionalContext": msg}}))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    try:
        main()
    except Exception as e:
        print(f"檢查自己出錯，已放行：{e!r}", file=sys.stderr)
