# AI-Based Invisible Cloak on Ubuntu

An AI-powered invisible cloak effect using MediaPipe Selfie Segmentation that runs in real-time on your webcam. This project creates a Harry Potter-style invisibility effect by segmenting the person from the background and replacing them with a pre-captured background image.

## Project Overview

This project demonstrates computer vision and AI segmentation techniques to create an invisible cloak effect without requiring any colored cloth. It uses the lightweight MediaPipe Selfie Segmentation model (~4.8 MB) for real-time person detection and segmentation.

**Key Features:**
- Real-time person segmentation using MediaPipe
- No colored cloth required (unlike traditional chroma-key methods)
- Lightweight model optimized for performance
- Modular, clean, and maintainable code structure
- Ubuntu-optimized with proper error handling
- Configurable via YAML file
- Command-line interface with multiple options
- FPS counter and debug visualization modes

## How the Invisible Cloak Effect Works

### Concept Explanation

1. **Background Capture**: Before the person enters the frame, the application captures a clean background image by reading multiple frames to ensure stability.

2. **Person Segmentation**: Using MediaPipe's Selfie Segmentation model, the application identifies which pixels belong to the person and which belong to the background in each frame.

3. **Mask Generation**: The model outputs a segmentation mask where each pixel has a value between 0 (background) and 1 (person). This is converted to a binary mask.

4. **Invisibility Effect**: The person region (identified by the mask) is replaced with the corresponding region from the pre-captured background, making the person appear invisible.

5. **Real-time Processing**: This process happens for every frame from the webcam, creating a smooth real-time effect.

## About the MediaPipe Selfie Segmentation Model

**Model Specifications:**
- **Name**: MediaPipe Selfie Segmentation (General Model)
- **Format**: TensorFlow Lite (.tflite)
- **Size**: ~4.8 MB (small model, model_selection=0)
- **Input**: RGB image
- **Output**: Segmentation mask with values 0-1
- **Performance**: Optimized for real-time inference on CPU
- **Source**: Google MediaPipe

The model is automatically downloaded on first run from Google's MediaPipe assets repository.

## Ubuntu Setup Instructions

### System Requirements
- Ubuntu 20.04 or later
- Python 3.10 or higher
- Webcam
- Display server (X11 or Wayland)

### Install System Dependencies

```bash
# Update package list
sudo apt update

# Install Python and development tools
sudo apt install -y python3 python3-pip python3-venv

# Install OpenCV dependencies
sudo apt install -y libgl1 libglib2.0-0

# Optional: Add user to video group for camera access
sudo usermod -a -G video $USER
# Log out and log back in for group changes to take effect
```

## Installation and Dependencies

### 1. Clone or Download the Project

```bash
cd /home/lizania-dew-k/workspace/invisible
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Upgrade pip

```bash
pip install --upgrade pip
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies:**
- `mediapipe>=0.10.0` - AI segmentation model
- `opencv-python>=4.8.0` - Computer vision and camera handling
- `numpy>=1.24.0` - Numerical operations
- `pyyaml>=6.0` - Configuration file parsing

## How to Run

### Method 1: Using the run.sh Script (Recommended for Ubuntu)

```bash
./run.sh
```

This script automatically activates the virtual environment and runs the application.

### Method 2: Direct Python Execution

```bash
source venv/bin/activate
python src/main.py
```

### With Command-Line Options

```bash
# Enable debug mode (shows mask and original frame)
./run.sh --debug

# Use a different camera
./run.sh --camera-index 1

# Override resolution
./run.sh --width 1280 --height 720

# Combine multiple options
./run.sh --debug --camera-index 0 --width 800 --height 600
```

### Controls

- Press **'q'** to quit the application
- Press **Ctrl+C** in terminal to force stop

## Configuration Guide

The application is configured via `config.yaml`. Here's what each section controls:

### Camera Settings
```yaml
camera:
  index: 0          # Camera device index (0 for default webcam)
  width: 640        # Frame width in pixels
  height: 480       # Frame height in pixels
```

### Model Settings
```yaml
model:
  path: models/selfie_segmentation.tflite
  download_if_missing: true
  download_url: https://storage.googleapis.com/mediapipe-assets/selfie_segmentation.tflite
```

### Processing Settings
```yaml
processing:
  background_capture_frames: 60  # Number of frames to capture for background
  show_debug: false              # Show debug windows (mask, original frame)
```

### Display Settings
```yaml
display:
  window_name: Invisible Cloak AI (Ubuntu)
  show_fps: true                 # Display FPS counter on screen
```

### Logging Settings
```yaml
logging:
  level: INFO                    # Log level: DEBUG, INFO, WARNING, ERROR
  log_to_file: false             # Save logs to file
  log_file_path: logs/app.log    # Log file location
```

## Command Line Options

| Option | Type | Description |
|--------|------|-------------|
| `--debug` | flag | Enable debug mode and show extra windows (mask, raw frame) |
| `--camera-index` | int | Override camera index defined in config.yaml |
| `--width` | int | Override frame width |
| `--height` | int | Override frame height |

**Examples:**

```bash
# Basic usage
source venv/bin/activate && python src/main.py

# Debug mode
source venv/bin/activate && python src/main.py --debug

# Different camera
source venv/bin/activate && python src/main.py --camera-index 1

# Custom resolution
source venv/bin/activate && python src/main.py --width 1280 --height 720
```

## Troubleshooting on Ubuntu

### Camera Not Opening

**Error**: `Failed to open camera 0`

**Solutions:**
1. Check if camera is in use by another application:
   ```bash
   lsof /dev/video0
   ```

2. Verify camera is detected:
   ```bash
   ls -l /dev/video*
   ```

3. Add user to video group:
   ```bash
   sudo usermod -a -G video $USER
   # Log out and log back in
   ```

4. Test camera with:
   ```bash
   ffplay /dev/video0
   ```

### DISPLAY Errors

**Error**: `cannot connect to X server` or `Could not initialize video system`

**Solutions:**
1. Ensure you're running in a graphical session (not SSH without X forwarding)

2. Check DISPLAY variable:
   ```bash
   echo $DISPLAY
   ```

3. For SSH with X forwarding:
   ```bash
   ssh -X user@host
   ```

4. For Wayland, try:
   ```bash
   export QT_QPA_PLATFORM=wayland
   ```

### Missing Libraries

**Error**: `ImportError: libGL.so.1: cannot open shared object file`

**Solution:**
```bash
sudo apt install -y libgl1 libglib2.0-0
```

### Model Download Fails

**Error**: `Failed to download model`

**Solutions:**
1. Check internet connection
2. Manually download the model:
   ```bash
   mkdir -p models
   wget https://storage.googleapis.com/mediapipe-assets/selfie_segmentation.tflite -O models/selfie_segmentation.tflite
   ```

### Low FPS / Performance Issues

**Solutions:**
1. Reduce resolution in config.yaml:
   ```yaml
   camera:
     width: 320
     height: 240
   ```

2. Close other applications using the camera or CPU

3. Disable debug mode if enabled

## Project Structure

```
invisible/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── config.yaml                  # Configuration file
├── .gitignore                   # Git ignore rules
├── run.sh                       # Ubuntu run script
├── src/
│   ├── __init__.py
│   ├── main.py                  # Main entry point
│   ├── background.py            # Background capture logic
│   ├── segmentor.py             # MediaPipe segmentation wrapper
│   ├── invisibility_engine.py  # Core effect logic
│   └── utils/
│       ├── __init__.py
│       ├── logger.py            # Logging configuration
│       ├── config_loader.py    # YAML config loader
│       └── model_downloader.py # Model download utility
├── tests/
│   ├── __init__.py
│   ├── test_config_loader.py
│   ├── test_model_downloader.py
│   └── test_segmentor_mask_shape.py
├── models/                      # Model files (auto-downloaded)
│   └── selfie_segmentation.tflite
└── logs/                        # Log files (if enabled)
```

## Ideas for Future Enhancements

1. **Multiple Background Modes**
   - Static image backgrounds
   - Video backgrounds
   - Blur effect instead of replacement

2. **Advanced Segmentation**
   - Support for multiple people
   - Partial invisibility (transparency control)
   - Edge smoothing and feathering

3. **Recording and Playback**
   - Save output video to file
   - Screenshot capture
   - GIF generation

4. **Performance Optimizations**
   - GPU acceleration with CUDA
   - Multi-threading for processing
   - Frame skipping for lower-end systems

5. **UI Improvements**
   - GUI for configuration
   - On-screen controls
   - Real-time parameter adjustment

6. **Additional Effects**
   - Color grading
   - Special effects overlays
   - Green screen mode

7. **Cross-Platform Support**
   - Windows and macOS versions
   - Mobile app (Android/iOS)
   - Web-based version with WebRTC

## License

This project is for educational purposes. MediaPipe is licensed under Apache License 2.0.

## Credits

- **MediaPipe**: Google's MediaPipe framework for the segmentation model
- **OpenCV**: Computer vision library for camera handling and image processing
- **Python Community**: For excellent libraries and tools

---

**Enjoy your invisible cloak! 🧙‍♂️✨**
