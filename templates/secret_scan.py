"""commit 前掃金鑰。裝在 git 上，誰、從哪個終端機 commit 都會跑。

  python tools/secret_scan.py --install    裝到這個 repo（換電腦要再跑一次）
  python tools/secret_scan.py --selftest   測試
  python tools/secret_scan.py              掃目前 staged 的內容
"""
import pathlib
import re
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

BAD_NAME = re.compile(r"(^|/)(\.env(\.(?!example$)[^/]+)?|[^/]+\.(pem|key|p12|pfx|keystore|jks|db|sqlite3?))$", re.I)

# 比對完整的值，不要比對「看起來像」的描述，不然會擋到說明文件和這支程式自己
BAD_TEXT = {
    "私鑰": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "登入憑證": re.compile(r"\beyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]{10,}"),
    "雲端存取金鑰": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "帶密碼的連線字串": re.compile(r"\b[a-z][a-z0-9+]*://[^\s:/@<>{}$]+:[^\s@<>{}$]{6,}@[\w.-]+"),
}


def scan(name, lines):
    """回傳抓到的問題。只印檔名、行號、種類，不印金鑰本身。"""
    hits = [f"{name}：這種檔不該進版控"] if BAD_NAME.search(name) else []
    for no, line in lines:
        hits += [f"{name}:{no}：{kind}" for kind, p in BAD_TEXT.items() if p.search(line)]
    return hits


def git(*args):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], capture_output=True)
    if r.returncode:
        sys.exit("git 執行失敗，擋下 commit：" + r.stderr.decode("utf-8", "replace"))
    return r.stdout.decode("utf-8", "replace")


def staged():
    for name in git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").split("\0"):
        if name:
            text = git("show", f":{name}")
            yield name, [] if "\0" in text else list(enumerate(text.splitlines(), 1))


def install():
    hook = pathlib.Path(git("rev-parse", "--git-path", "hooks").strip(), "pre-commit")
    if hook.exists() and "secret_scan" not in hook.read_text("utf-8", "replace"):
        sys.exit(f"已經有別的 pre-commit，沒有覆蓋：{hook}")
    hook.parent.mkdir(parents=True, exist_ok=True)
    py, me = pathlib.Path(sys.executable).as_posix(), pathlib.Path(__file__).resolve().as_posix()
    # 找不到 Python 或這支程式時，exec 會失敗，commit 就被擋下
    hook.write_text(f'#!/bin/sh\n# secret_scan\nexec "{py}" "{me}"\n', encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    print(f"已安裝：{hook}")


def selftest():
    jwt = ".".join(["eyJ" + "a" * 20, "b" * 20, "c" * 20])  # 組出來的，避免自己被掃到
    cases = [
        ("a.txt", "-----BEGIN " + "PRIVATE KEY-----", True),
        ("a.txt", "token = " + jwt, True),
        ("a.txt", "AKIA" + "A" * 16, True),
        ("a.txt", "postgresql://user:" + "secret123@db.internal/x", True),
        (".env", "", True),
        ("conf/server.key", "", True),
        ("a.md", "金鑰的開頭會是 eyJ，請不要貼上來", False),
        ("a.md", "postgresql://<user>:<password>@<host>/x", False),
        (".env.example", "TOKEN=", False),
        ("keyboard.py", "key = 1", False),
    ]
    wrong = [c for c in cases if bool(scan(c[0], [(1, c[1])])) != c[2]]
    for name, _, want in wrong:
        print(f"  不符預期：{name} 應該{'擋' if want else '放行'}")
    print(f"{'失敗' if wrong else '通過'}：{len(cases)} 個案例，其中 {sum(not c[2] for c in cases)} 個是不該擋的；不符 {len(wrong)}")
    return 1 if wrong else 0


def main():
    files = list(staged())
    hits = [h for name, lines in files for h in scan(name, lines)]
    print(f"掃了 {len(files)} 個檔、{sum(len(l) for _, l in files)} 行，抓到 {len(hits)} 處")
    for h in hits:
        print("  " + h)
    return 1 if hits else 0


if __name__ == "__main__":
    if "--install" in sys.argv:
        install()
    else:
        sys.exit(selftest() if "--selftest" in sys.argv else main())
