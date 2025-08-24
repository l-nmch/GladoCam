"""Drawing utilities for Face Tracker visualization."""

import cv2
from src.settings import settings


def draw_cross(img, center, size=8, thickness=1, color=(0, 255, 0)):
    """Draw a cross at the specified center."""
    x, y = map(int, center)
    cv2.line(img, (x - size, y), (x + size, y), color, thickness, cv2.LINE_AA)
    cv2.line(img, (x, y - size), (x, y + size), color, thickness, cv2.LINE_AA)


def draw_face_box(img, face):
    """Draw a rectangle around the detected face."""
    x, y, w, h = face
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 175, 255), 2)


def draw_deadzone(img):
    """Draw a circle representing the deadzone around the image center."""
    h, w = img.shape[:2]
    center = (w // 2, h // 2)
    diag_half = ((w / 2) ** 2 + (h / 2) ** 2) ** 0.5
    radius = int(settings.deadzone * diag_half)
    cv2.circle(img, center, radius, (0, 255, 255), 1, cv2.LINE_AA)


def draw_dx_dy_lines(img, smooth_center):
    """Draw horizontal (dx) and vertical (dy) lines to the smoothed center."""
    h, w = img.shape[:2]
    center_img = (w // 2, h // 2)
    if smooth_center is not None:
        cx, cy = map(int, smooth_center)
        # dx line
        cv2.line(img, center_img, (cx, center_img[1]), (0, 255, 0), 2)
        # dy line
        cv2.line(img, (cx, center_img[1]), (cx, cy), (255, 0, 0), 2)
        # distance line
        cv2.line(img, center_img, (cx, cy), (0, 255, 255), 2)


def draw_info_text(img, dx, dy, dist_norm, servo0, servo2, mode):
    """Draw all tracking information on the image."""
    cv2.putText(img, f"dx={dx:.1f} dy={dy:.1f}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    cv2.putText(img, f"dist_norm={dist_norm:.3f}", (10, 55),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    cv2.putText(img, f"servo0={servo0:.1f} servo2={servo2:.1f}", (10, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 200, 0), 2)
    cv2.putText(img, f"mode={mode}", (10, 105),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 100, 100), 2)
