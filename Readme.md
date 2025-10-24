# OpenCV Course

This repository contains a comprehensive OpenCV course in Python, covering fundamental concepts and practical applications of computer vision using the OpenCV library.

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Scripts](#scripts)
- [Utils](#utils)
- [Datasets](#datasets)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

## Overview

This course introduces you to OpenCV, a powerful library for computer vision tasks. Through hands-on scripts and examples, you'll learn how to:

- Read and display images and videos
- Resize and scale frames
- Change video resolution
- Apply basic image processing techniques

The course is structured with practical examples that build upon each other, making it easy to follow along and experiment.

## Prerequisites

- Python 3.7 or higher
- Basic understanding of Python programming
- Familiarity with image and video concepts is helpful but not required

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/OpenCv_Course.git
   cd OpenCv_Course
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Project Structure

```
OpenCv_Course/
├── Datasets/
│   ├── images/
│   │   └── profile.jpg
│   └── Videos/
│       └── video1.mp4
├── Notebooks/
├── Scripts/
│   ├── pyqt.py
│   ├── readImages.py
│   ├── readVideo.py
│   ├── scaleImageFrame.py
│   ├── scaleResolution.py
│   └── ScaleVideoFrame.py
├── Utils/
│   ├── __init__.py
│   ├── scale.py
│   └── scaleRes.py
├── .gitignore
├── Readme.md
└── requirements.txt
```

## Scripts

### Basic Operations
- [`readImages.py`](Scripts/readImages.py) - Demonstrates how to read and display images using OpenCV
- [`readVideo.py`](Scripts/readVideo.py) - Shows how to read and display video files

### Scaling and Resizing
- [`scaleImageFrame.py`](Scripts/scaleImageFrame.py) - Resizes image frames using a custom scaling function
- [`ScaleVideoFrame.py`](Scripts/ScaleVideoFrame.py) - Applies scaling to video frames in real-time
- [`scaleResolution.py`](Scripts/scaleResolution.py) - Changes video capture resolution for live video

### Additional
- [`pyqt.py`](Scripts/pyqt.py) - Integration with PyQt for GUI applications (implementation details may vary)

## Utils

- [`scale.py`](Utils/scale.py) - Contains the `rescaleFrame()` function for resizing frames
- [`scaleRes.py`](Utils/scaleRes.py) - Provides `changeResolution()` function for adjusting video capture resolution

## Datasets

The `Datasets/` directory contains sample media files for testing the scripts:
- `images/profile.jpg` - Sample image for image processing examples
- `Videos/video1.mp4` - Sample video for video processing examples

## Usage

Each script can be run independently. For example:

```bash
python Scripts/readImages.py
```

Make sure you're in the project root directory when running the scripts, as they use relative paths to access the dataset files.

### Key Concepts Covered

1. **Reading Media**: Using `cv.imread()` for images and `cv.VideoCapture()` for videos
2. **Displaying Content**: Using `cv.imshow()` and `cv.waitKey()` for interactive display
3. **Frame Manipulation**: Resizing frames with custom functions
4. **Video Processing**: Handling video streams and frame-by-frame processing
5. **Resolution Control**: Adjusting capture properties for live video

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.