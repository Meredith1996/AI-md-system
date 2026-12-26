# bat — Windows 雙擊啟動的範本

[回目錄](../README.md)

把常用操作做成雙擊就能跑的檔。只有一個範本 [launcher.bat](launcher.bat)：**複製後改檔名，檔名就是要執行的命令。** 例如改名 `check.bat`，就會執行 `tools\project_cli.py check`。

`project_cli.py` 是你自己的命令列程式，這裡沒有附。流程、檢查和安全限制都寫在那裡；bat 只負責啟動，並把結束碼原樣傳回來。

| 建議的檔名 | 做什麼 |
|---|---|
| `work.bat` | 開本機環境，看目前進度 |
| `check.bat` | commit 前的檢查 |
| `firstrun.bat` | 用全新狀態走一次第一次使用 |
| `release.bat` | 上線閘門 |

位置不同就設環境變數：`PROJECT_ROOT`、`PROJECT_PYTHON`、`PROJECT_CLI`。給其他腳本呼叫時設 `NO_PAUSE=1`，結束就不會停下來等按鍵。

- 不要把密碼、金鑰、網址寫進 bat。
- 雙擊不等於同意上線。上線的目標、內容和確認，都要由命令列程式再問一次。
