@echo off
rem Copy and rename this file: the file name becomes the CLI command.
rem   check.bat   runs  tools\project_cli.py check
rem   release.bat runs  tools\project_cli.py release
setlocal
chcp 65001 >nul 2>&1
if not defined PROJECT_ROOT for %%I in ("%~dp0..") do set "PROJECT_ROOT=%%~fI"
if not defined PROJECT_PYTHON set "PROJECT_PYTHON=%PROJECT_ROOT%\.venv\Scripts\python.exe"
if not defined PROJECT_CLI set "PROJECT_CLI=%PROJECT_ROOT%\tools\project_cli.py"
set "RC=1"
if not exist "%PROJECT_PYTHON%" echo [ERROR] Python not found: "%PROJECT_PYTHON%"& goto end
if not exist "%PROJECT_CLI%" echo [ERROR] CLI not found: "%PROJECT_CLI%"& goto end
"%PROJECT_PYTHON%" "%PROJECT_CLI%" %~n0 %*
set "RC=%errorlevel%"
:end
if not defined NO_PAUSE pause
endlocal & exit /b %RC%
