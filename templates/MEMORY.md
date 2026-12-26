# MEMORY.md

索引，每次載入。一件事一行，只放連結和一句話，不放內容。

```markdown
- [合作方式](user-and-collab.md) — <回覆語言、先要計畫、範圍變大先問>
- [目前目標](current-focus.md) — <唯一焦點、哪些日期不能動>
- [否決過的方案](obsolete-log.md) — **提新方案前先讀**
```

以下是單則記憶的格式，用的時候各自存成一個檔。

## 一般格式

```markdown
---
name: plan-before-code
description: 大改動先給計畫，不直接寫程式
metadata:
  type: feedback   # user / feedback / project / reference / obsolete
---

大改動先給計畫和估時，等我說開始。範圍要變大，先停下來問。

**Why:** 計畫錯了改一行字，程式錯了改好幾個檔。
**How to apply:** 收到「做 X」，先回：要動哪些檔、風險、估時、不確定的地方。
```

`feedback` 一定要寫 `Why`，AI 才推得到長得不一樣但道理相同的情況。

## 否決過的方案

```markdown
---
name: obsolete-log
description: 否決或被取代的方案。提新方案前先讀
metadata:
  type: obsolete
---

## 已經不成立的狀態
- 「等 <A> 做完才能做 <B>」：<日期> 已解除。看到還這樣寫的地方就當場改。

## 否決過的方案
- <方案>（<日期>）：理由 <...>。改用 <...>。
```
