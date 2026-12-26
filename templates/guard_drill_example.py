"""演練的範例：故意弄壞，證明 guard_example.py 真的會紅。

改過檢查的比對邏輯就重跑這支。每次都在暫存資料夾建一份小專案，不會弄髒你的 repo。
"""
import pathlib
import subprocess
import sys
import tempfile

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

GUARD = pathlib.Path(__file__).resolve().with_name("guard_example.py")
GOOD = {"README.md": "[說明](docs/a.md)\n", "docs/a.md": "[回去](../README.md)\n"}

# (名稱, 要改的檔, 該不該紅, 紅的時候輸出裡一定要有的字)
CASES = [
    ("連結指到不存在的檔", {"README.md": "[說明](docs/b.md)\n"}, True, "docs/b.md"),
    ("子資料夾的連結壞掉", {"docs/a.md": "[回去](README.md)\n"}, True, "docs/a.md:1"),
    ("HTML 的連結壞掉", {"i.html": '<a href="gone.md">x</a>\n'}, True, "gone.md"),
    ("一條連結都沒有", {"README.md": "x\n", "docs/a.md": "x\n"}, True, "一條連結都沒驗到"),
    ("沒有改任何東西", {}, False, ""),
    ("外部網址不歸它管", {"docs/a.md": "[x](https://example.com/none)\n"}, False, ""),
    ("程式碼區塊裡的範例連結", {"docs/a.md": "```\n[x](none.md)\n```\n"}, False, ""),
    ("連結後面帶段落名稱", {"docs/a.md": "[x](../README.md#top)\n"}, False, ""),
]


def run(files):
    with tempfile.TemporaryDirectory() as d:
        for name, text in files.items():
            p = pathlib.Path(d, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        r = subprocess.run([sys.executable, str(GUARD), d], capture_output=True, timeout=30)
        return r.returncode, (r.stdout + r.stderr).decode("utf-8", "replace")


def main():
    bad = 0
    for name, change, should_fail, marker in CASES:
        code, out = run({**GOOD, **change})
        # 只看結束碼不夠：它可能是因為別的原因紅的，所以要核對印出來的字
        ok = code == 1 and marker in out if should_fail else code == 0
        bad += not ok
        print(f"  {'符合' if ok else '不符'}｜{'該紅' if should_fail else '該過'}｜{name}")
        if not ok:
            print("     " + out.strip())
    passes = sum(not c[2] for c in CASES)
    print(f"{'失敗' if bad else '通過'}：{len(CASES)} 種情況，其中 {passes} 種是不該擋的；不符 {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
