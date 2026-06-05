# AI Vision Pro - Real Time Face Detection System

## Overview

AI Vision Pro is a real-time face detection system developed using Python and OpenCV. The application detects human faces through a webcam feed and provides a professional AI dashboard displaying face count, system performance, lighting conditions, and real-time status updates.

The project is designed to demonstrate fundamental Computer Vision concepts and real-time AI-powered face detection.

---

## Features

### Real-Time Face Detection

* Detects human faces using OpenCV Haar Cascade Classifier.
* Draws bounding boxes around detected faces.
* Displays face verification labels.

### AI Dashboard

* Real-time detection status.
* Face verification monitoring.
* Professional monitoring interface.

### Face Counter

* Displays the number of faces detected in the current frame.

### FPS Monitoring

* Calculates and displays Frames Per Second (FPS).
* Provides real-time performance monitoring.

### Live Timestamp

* Displays current date and time during execution.

### Low-Light Enhancement

* Histogram equalization for improved visibility.
* Automatic brightness enhancement.
* Better performance in dim lighting environments.

### Lighting Analysis

* Detects lighting conditions.
* Displays:

  * NORMAL LIGHT
  * LOW LIGHT

### Low-Light Warning System

* Generates warning messages when lighting conditions become poor.

### Screenshot Capture

* Press **S** to save screenshots instantly.
* Screenshots are stored with timestamps.

### Multiple Face Detection

* Detects and tracks multiple faces simultaneously.

### Smart Status Monitoring

* AI VISION: FACE VERIFIED
* AI VISION: NO FACE FOUND

### User Controls

* Press **S** → Capture Screenshot
* Press **Q** → Exit Application
* Press **ESC** → Exit Application

---

## Technologies Used

* Python
* OpenCV
* Haar Cascade Classifier
* NumPy
* Computer Vision

---

## Project Structure

Face_Detection_App/

├── face_detection.py

├── README.md

├── requirements.txt

├── screenshots/

└── captured_images/

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python face_detection.py
```

---

## Requirements

```text
opencv-python
numpy
```

---

## Expected Output

Dashboard displays:

```text
AI VISION: FACE VERIFIED
Faces Detected: 1
FPS: 30
Date & Time
Lighting: NORMAL LIGHT
```

When no face is detected:

```text
AI VISION: NO FACE FOUND
Faces Detected: 0
Lighting: LOW LIGHT
LOW LIGHT DETECTED
```

---

## Learning Outcomes

Through this project, I learned:

* Computer Vision Fundamentals
* Image Processing
* Face Detection Techniques
* OpenCV Framework
* Real-Time Video Processing
* Performance Monitoring using FPS
* Lighting Analysis
* GUI Overlay Design

---

## Future Enhancements

* MediaPipe Face Detection
* Face Recognition System
* Attendance Management System
* Liveness Detection
* Blink Detection
* Emotion Recognition
* Deep Learning Face Detection
* Face Mask Detection

---

## Author

AI Internship Project

Developed using Python, OpenCV, and Computer Vision technologies.
