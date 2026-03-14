@echo off
setlocal

cd /d "%~dp0"

set "WIDTH=1280"
set "HEIGHT=720"
set "FPS=30"
set "FMT=rgb"
set "DEVICE=Unity Video Capture"

set "VIDEO=%~1"
if "%VIDEO%"=="" set "VIDEO=virtual.mp4"

echo [Info] Probing UnityCapture formats...
python virtual_cam.py --probe --width %WIDTH% --height %HEIGHT% --fps %FPS%
if errorlevel 1 (
  echo [Error] Probe failed. Make sure Python dependencies are installed.
  pause
  exit /b 1
)

if exist "%VIDEO%" (
  echo [Info] Starting virtual camera from "%VIDEO%"
  python virtual_cam.py "%VIDEO%" --width %WIDTH% --height %HEIGHT% --fps %FPS% --fmt %FMT% --device "%DEVICE%"
) else (
  echo [Error] Video file "%VIDEO%" not found.
  echo [Hint] Put virtual.mp4 in this folder or run: run_virtual_cam.bat yourvideo.mp4
  pause
  exit /b 1
)

endlocal
