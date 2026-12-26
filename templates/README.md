# templates — 可以直接複製的檔案

[回目錄](../README.md)。角括號 `<...>` 是要你填的地方。不要一天裝完，順序見 [07](../07-adopt.md)。

| 檔案 | 放哪 | 做什麼 |
|---|---|---|
| [CLAUDE.md](CLAUDE.md) | repo 根目錄 | 規則檔骨架 |
| [MEMORY.md](MEMORY.md) | agent 的記憶目錄 | 索引與單則記憶的格式 |
| [work.txt](work.txt)、[journal.txt](journal.txt)、[evidence.txt](evidence.txt) | `task/` | 還要做什麼、發生什麼、怎麼證明 |
| [POSTMORTEMS.md](POSTMORTEMS.md) | repo 根目錄 | 事故記錄 |
| [SKILL.md](SKILL.md) | `.claude/skills/delivery-gate/` | 宣告「做完了」之前走一次的清單 |
| [settings.json](settings.json) | `.claude/` | 把下面兩支攔截掛上 |
| [hook_pre_bash.py](hook_pre_bash.py) | `tools/hooks/` | 指令送出前攔截 |
| [hook_post_edit.py](hook_post_edit.py) | `tools/hooks/` | 檔案寫入後檢查 |
| [secret_scan.py](secret_scan.py) | `tools/` | commit 前掃金鑰，`--install` 裝到 git |
| [guard_example.py](guard_example.py) | `tools/` | 檢查的範例：文件裡的相對連結都通嗎 |
| [guard_drill_example.py](guard_drill_example.py) | `tools/` | 演練：故意弄壞，確認上面那支會紅 |

五支程式只用 Python 標準函式庫，可以先在這個 repo 試跑：

```bash
python templates/hook_pre_bash.py --selftest
python templates/hook_post_edit.py --selftest
python templates/secret_scan.py --selftest
python templates/guard_example.py .
python templates/guard_drill_example.py
```
