import os

os.system("mode con: cols=40 lines=8")
import cv2
import time
from datetime import datetime

# ==========================================
# LOAD FACE DETECTOR
# ==========================================

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# ==========================================
# OPEN WEBCAM
# ==========================================

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not cap.isOpened():
    print("Error: Cannot access webcam")
    exit()

# ==========================================
# FPS VARIABLES
# ==========================================

prev_time = 0

# ==========================================
# MAIN LOOP
# ==========================================

while True:

    ret, frame = cap.read()

    if not ret:
        print("Failed to read frame")
        break

    # ======================================
    # GRAYSCALE + LOW LIGHT ENHANCEMENT
    # ======================================

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    gray = cv2.equalizeHist(gray)

    alpha = 1.5
    beta = 30

    enhanced = cv2.convertScaleAbs(
        gray,
        alpha=alpha,
        beta=beta
    )

    # ======================================
    # FACE DETECTION
    # ======================================

    faces = face_cascade.detectMultiScale(
        enhanced,
        scaleFactor=1.2,
        minNeighbors=8,
        minSize=(80, 80)
    )

    # ======================================
    # LIGHTING ANALYSIS
    # ======================================

    brightness = gray.mean()

    if brightness < 50:
        lighting_status = "LOW LIGHT"
        lighting_color = (0, 0, 255)
    else:
        lighting_status = "NORMAL LIGHT"
        lighting_color = (0, 255, 0)

    # ======================================
    # FPS
    # ======================================

    current_time = time.time()

    fps = (
        1 / (current_time - prev_time)
        if prev_time != 0
        else 0
    )

    prev_time = current_time

    # ======================================
    # DATE & TIME
    # ======================================

    live_time = datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

    # ======================================
    # STATUS
    # ======================================

    status = "AI VISION: NO FACE FOUND"
    status_color = (0, 0, 255)

    if len(faces) > 0:
        status = "AI VISION: FACE DETECTED"
        status_color = (0, 255, 0)

    # ======================================
    # DASHBOARD
    # ======================================

    cv2.rectangle(
        frame,
        (10, 10),
        (650, 270),
        (40, 40, 40),
        -1
    )

    cv2.putText(
        frame,
        status,
        (20, 45),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        status_color,
        2
    )

    cv2.putText(
        frame,
        f"Faces Detected: {len(faces)}",
        (20, 85),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20, 125),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 0),
        2
    )

    cv2.putText(
        frame,
        live_time,
        (20, 165),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        f"Lighting: {lighting_status}",
        (20, 205),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        lighting_color,
        2
    )

    if brightness < 50:

        cv2.putText(
            frame,
            "LOW LIGHT DETECTED",
            (20, 245),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

    # ======================================
    # DRAW FACE BOXES
    # ======================================

    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 255),
            3
        )

        cv2.putText(
            frame,
            "FACE DETECTED",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

    # ======================================
    # INSTRUCTIONS
    # ======================================

    cv2.putText(
        frame,
        "Press S = Screenshot | Q or ESC = Exit",
        (20, frame.shape[0] - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # ======================================
    # SHOW WINDOW
    # ======================================

    cv2.imshow(
        "AI Vision Pro - Real Time Face Detection",
        frame
    )

    # ======================================
    # KEYBOARD CONTROLS
    # ======================================

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):

        filename = datetime.now().strftime(
            "face_capture_%Y%m%d_%H%M%S.jpg"
        )

        cv2.imwrite(
            filename,
            frame
        )

        print(
            f"Screenshot Saved: {filename}"
        )

    if key == ord('q') or key == 27:
        break

# ==========================================
# RELEASE RESOURCES
# ==========================================

cap.release()
cv2.destroyAllWindows()