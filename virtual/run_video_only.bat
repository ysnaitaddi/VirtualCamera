@echo off
setlocal

cd /d "%~dp0"

set "VIDEO=%~1"
if "%VIDEO%"=="" set "VIDEO=virtual.mp4"

if not exist "%VIDEO%" (
  echo [Error] Video file "%VIDEO%" not found in %CD%
  pause
  exit /b 1
)

echo [Info] Stopping old virtual_cam.py processes...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-CimInstance Win32_Process -Filter \"name='python.exe'\" | Where-Object { $_.CommandLine -like '*virtual_cam.py*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"

echo [Info] Starting video-only stream: "%VIDEO%"
python virtual_cam.py "%VIDEO%" --width 1280 --height 720 --fps 30 --fmt rgb --device "Unity Video Capture"

endlocal
