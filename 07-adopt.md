# 07 — 怎麼開始

[06 每天怎麼跑](06-daily-loop.md)｜[回目錄](README.md)

**不要整套照抄。** 你踩的坑不一樣，需要的攔截和檢查也不一樣。先拿最小的一組，剩下的讓事故告訴你。

## 第一天：30 分鐘

1. 複製 [CLAUDE.md](templates/CLAUDE.md)，只填專案概觀和常用指令。這時候寫的規則多半是猜的，先不要寫。
2. 複製 [work.txt](templates/work.txt)，把手上的工作一件一行寫進去。
3. 裝上掃金鑰的檢查：把 [secret_scan.py](templates/secret_scan.py) 放進 `tools/`，執行 `python tools/secret_scan.py --install`。

## 第一週：讓它轉起來

- 動手前貼 [先要計畫](prompts/03-plan-not-code.md)。只做一件的話，做這件。
- 出事後貼 [事故轉檢查](prompts/04-postmortem-to-guard.md)。
- 做完後照 [交付檢查](templates/SKILL.md) 走一次。

## 第一個月

| 什麼時候 | 做什麼 |
|---|---|
| 第二週 | 把這週犯過的一個錯，寫進 [hook_pre_bash.py](templates/hook_pre_bash.py)，照 [settings.json](templates/settings.json) 掛上 |
| 第三週 | 挑一件「做完也看不出錯」的事寫成檢查，照 [guard_example.py](templates/guard_example.py) 的形狀，並附 [演練](templates/guard_drill_example.py) |
| 第四週 | 規則檔第一次[瘦身](prompts/06-rules-file-diet.md)，設行數上限 |
| 一個對話忙不過來時 | 分成統籌和動手的，開始[派工](prompts/07-dispatch-and-accept.md) |

適合寫成檢查的：文件寫的數量和實際數量、「一律要走某個函式」有幾處沒走、索引指的東西還在不在、兩份應該一樣的常數。

## 常見問題

**專案很小，需要這麼多嗎？** 不用。一份短的規則檔、「先要計畫」的習慣、一份事故記錄就夠了。

**AI 不照規則做怎麼辦？** 很正常，規則越多越容易漏。先想機器能不能擋；不行就要求它印出看得到的結果，例如「開頭先列出你查了什麼」。

**多人團隊能用嗎？** 記憶分層、四層防線、事故轉檢查可以。任務檔要換成專案管理工具，個人記憶要換成團隊共用的決策紀錄，「你定案」要換成 code review。
