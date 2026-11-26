@echo off
chcp 65001 >nul
setlocal

set "PORT=9222"
set "PROFILE_DIR=D:\Flow\.chrome-profile"
set "FLOW_URL=https://flow.google.com"

set "CHROME_EXE="
if exist "%ProgramFiles%\Google\Chrome\Application\chrome.exe" set "CHROME_EXE=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
if not defined CHROME_EXE if exist "%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe" set "CHROME_EXE=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
if not defined CHROME_EXE if exist "%LocalAppData%\Google\Chrome\Application\chrome.exe" set "CHROME_EXE=%LocalAppData%\Google\Chrome\Application\chrome.exe"

if not defined CHROME_EXE (
    echo [ERROR] Google Chrome not found.
    pause
    exit /b 1
)

if not exist "%PROFILE_DIR%" mkdir "%PROFILE_DIR%"

echo [Flow Studio] Launching dedicated Chrome for Google Flow...
echo   Chrome : %CHROME_EXE%
echo   Profile: %PROFILE_DIR%
echo   CDP URL: http://127.0.0.1:%PORT%
echo   Page   : %FLOW_URL%
echo.

start "FlowStudioChrome" "%CHROME_EXE%" --remote-debugging-port=%PORT% --user-data-dir="%PROFILE_DIR%" --no-first-run --no-default-browser-check --start-maximized "%FLOW_URL%"

echo [OK] Chrome window launched!
echo      Please sign in to your Google account in the opened Chrome window,
echo      open https://labs.google/fx/tools/flow and enter a project.
echo.
pause
