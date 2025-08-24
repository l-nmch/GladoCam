"""Camera handling and face detection using OpenCV."""

import cv2
from .settings import settings


def init_camera():
    """Open the camera and return a VideoCapture object."""
    cap = cv2.VideoCapture(settings.cam_index)
    if not cap.isOpened():
        raise SystemExit("Could not open camera")
    return cap


def load_face_cascade():
    """Load the Haar cascade for face detection."""
    cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    if cascade.empty():
        raise SystemExit("Haar cascade not found")
    return cascade


def detect_faces(gray_frame, cascade):
    """Detect faces on a grayscale image."""
    return cascade.detectMultiScale(
        gray_frame,
        scaleFactor=settings.scale_factor,
        minNeighbors=settings.min_neighbors,
        minSize=(settings.min_face, settings.min_face),
        flags=cv2.CASCADE_SCALE_IMAGE,
    )
