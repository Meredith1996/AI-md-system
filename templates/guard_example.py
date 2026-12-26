"""檢查的範例：Markdown 和 HTML 裡的相對連結，指的檔案都在嗎？

用法：python guard_example.py [資料夾]

換成你自己的檢查時，留住這個形狀：
  · 通過只印一行，而且有數字
  · 失敗印出實際抓到的那一行
  · 一個都沒驗到＝失敗，不是通過
"""
import pathlib
import re
import sys
import urllib.parse

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

SKIP = {".git", "node_modules", ".venv", "__pycache__"}


def links(path):
    """逐行找出連結。程式碼區塊與行內程式碼裡的是範例，不算。"""
    in_code = False
    for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if path.suffix == ".md":
            if line.lstrip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            found = re.findall(r"\]\(([^)\s]+)\)", re.sub(r"`[^`]*`", "", line))
        else:
            found = re.findall(r'(?:href|src)="([^"]+)"', line)
        for target in found:
            if not re.match(r"[a-z][a-z0-9+.-]*:|//|#", target, re.I):
                yield no, target


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    files = [p for p in sorted(root.rglob("*")) if p.suffix in {".md", ".html"}
             and p.is_file() and not SKIP & set(p.relative_to(root).parts)]
    total, broken = 0, []
    for f in files:
        for no, target in links(f):
            total += 1
            dest = f.parent / urllib.parse.unquote(target.split("#")[0].split("?")[0])
            if not dest.exists():
                broken.append(f"{f.relative_to(root).as_posix()}:{no} → {target}")

    if not total:
        print(f"失敗：看了 {len(files)} 個檔，一條連結都沒驗到。資料夾對嗎？")
        return 1
    if broken:
        print(f"失敗：{total} 條連結，壞了 {len(broken)} 條")
        for b in broken:
            print("  " + b)
        return 1
    print(f"通過：{len(files)} 個檔、{total} 條相對連結，壞 0 條")
    return 0


if __name__ == "__main__":
    sys.exit(main())
