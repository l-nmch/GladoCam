"""Main face tracking logic."""

import time
import cv2
from .settings import settings
from . import servo


class FaceTracker:
    """Manages face tracking and servo movement."""

    def __init__(self):
        self.smooth_center = None
        self.prev_smooth_center = None
        self.last_dx = 0
        self.last_dy = 0
        self.last_face_time = time.time()
        self.scan_direction = 1

        # Init servo positions
        self.servo0 = settings.servo0_init
        self.servo2 = settings.servo2_init
        servo.move_servo(0, self.servo0)
        servo.move_servo(2, self.servo2)

    def update(self, frame, faces):
        """Update tracking logic based on face detection results."""
        h, w = frame.shape[:2]
        dx, dy, distance_norm = 0, 0, 0
        mode = "IDLE"

        if len(faces) > 0:
            # Take largest face
            self.last_face_time = time.time()
            x, y, fw, fh = max(faces, key=lambda r: r[2] * r[3])
            cx, cy = x + fw / 2, y + fh / 2

            # Exponential smoothing
            if self.smooth_center is None:
                self.smooth_center = (cx, cy)
            else:
                sx = settings.smooth_alpha * cx + (1 - settings.smooth_alpha) * self.smooth_center[0]
                sy = settings.smooth_alpha * cy + (1 - settings.smooth_alpha) * self.smooth_center[1]
                self.smooth_center = (sx, sy)

            # Derivatives for anti-jitter
            if self.prev_smooth_center is not None:
                dx_deriv = self.smooth_center[0] - self.prev_smooth_center[0]
                dy_deriv = self.smooth_center[1] - self.prev_smooth_center[1]
            else:
                dx_deriv, dy_deriv = 0, 0
            self.prev_smooth_center = self.smooth_center

            dx = self.smooth_center[0] - w / 2
            dy = self.smooth_center[1] - h / 2
            self.last_dx, self.last_dy = dx, dy

            # Distance from center (normalized)
            distance_px = (dx**2 + dy**2) ** 0.5
            diag_half = ((w / 2) ** 2 + (h / 2) ** 2) ** 0.5
            distance_norm = distance_px / diag_half

            # Move if outside deadzone
            if distance_norm > settings.deadzone:
                mode = "MOVE"
                factor = 1.0
                if abs(dx_deriv) > settings.max_deriv:
                    factor = settings.max_deriv / abs(dx_deriv)
                if abs(dy_deriv) > settings.max_deriv:
                    factor = min(factor, settings.max_deriv / abs(dy_deriv))
                self.servo0 += dx / (w / 2) * settings.speed_factor * factor
                self.servo2 += dy / (h / 2) * settings.speed_factor * factor

        else:
            elapsed = time.time() - self.last_face_time
            if elapsed > settings.no_face_timeout:
                # Scan mode
                self.servo2 = settings.servo2_init
                self.servo0 += self.scan_direction * 0.5
                if self.servo0 >= 120:
                    self.scan_direction = -1
                elif self.servo0 <= 40:
                    self.scan_direction = 1
                mode = "SCAN"
            else:
                # Inertia mode
                dx = self.last_dx * settings.continue_factor
                dy = self.last_dy * settings.continue_factor
                self.servo0 += dx / (w / 2) * settings.speed_factor
                self.servo2 += dy / (h / 2) * settings.speed_factor
                mode = "INERTIA"

        # Clamp and send to servos
        self.servo0 = max(0, min(180, self.servo0))
        self.servo2 = max(0, min(180, self.servo2))
        servo.move_servo(0, int(self.servo0))
        servo.move_servo(2, int(self.servo2))

        return dx, dy, distance_norm, mode
