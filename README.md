# VirtualCamera

VirtualCamera is a Python-based utility designed to play local video files directly into a virtual camera device. It leverages **UnityCapture** to create a virtual webcam driver that can be used in applications like Zoom, Discord, OBS, or browser-based video tools.

## Features

- **Video Streaming**: Stream local `.mp4` (and other Opencv-supported) files to a virtual camera.
- **UnityCapture Integration**: High-performance virtual camera backend for Windows.
- **Configurable Output**: Set custom resolution (width/height), FPS, and pixel formats (RGB/RGBA/BGR).
- **Format Probing**: Built-in tool to test which pixel formats are compatible with your current UnityCapture setup.
- **Local Preview**: Optional window to see what is being streamed in real-time.

## Project Structure

- `virtual/`: Contains the core Python implementation and helper batch files.
  - `virtual_cam.py`: Main streaming logic.
  - `run_virtual_cam.bat`: Recommended way to start the stream with common defaults.
  - `run_video_only.bat`: Simplified runner that handles process management.
  - `requirements.txt`: Python dependencies.
- `UnityCapture-master/`: The underlying driver source and installation files.
- `unitycapture_test.html`: A simple web tool to verify if the virtual camera is working in a browser.

## Prerequisites

1.  **Python 3.7+**
2.  **UnityCapture Driver**: This project requires the UnityCapture driver to be registered on your system.
    - Navigate to `UnityCapture-master\UnityCapture-master\Install\`.
    - Run `Install.bat` as Administrator.

## Installation

1.  Clone this repository.
2.  Install the Python dependencies:
    ```bash
    pip install -r virtual/requirements.txt
    ```

## Usage

### Simple Start
The easiest way to start is using the provided batch file. Place a video named `virtual.mp4` in the `virtual/` folder or drag-and-drop a video onto the batch file:
```cmd
cd virtual
run_virtual_cam.bat
```

### Manual Usage
You can run the script directly via Python for more control:
```bash
python virtual/virtual_cam.py your_video.mp4 --width 1280 --height 720 --fps 30 --preview
```

### Probing Formats
If you encounter errors, check which formats UnityCapture supports on your hardware:
```bash
python virtual/virtual_cam.py --probe
```

## Privacy & Security Note
This repository has been cleaned of hardcoded absolute paths and personal identifiers to ensure it is safe for public use.

## License
Refer to the `UnityCapture-master` folder for the original driver's license information.
