"""Main script for Face Tracker with logging on mode change."""

import cv2
from src import vision, tracker, draw, logger

log = logger.get_logger("FaceTracker")

def main():
    log.info("Starting Face Tracker...")
    cap = vision.init_camera()
    cascade = vision.load_face_cascade()
    face_tracker = tracker.FaceTracker()
    log.info("Face tracker initialized")

    prev_mode = None  # Track previous mode

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                log.warning("Failed to read frame from camera")
                break

            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = vision.detect_faces(gray_frame, cascade)
            dx, dy, dist_norm, mode = face_tracker.update(frame, faces)

            # Log only when mode changes
            if mode != prev_mode:
                log.info(f"Mode changed: {prev_mode} -> {mode} | "
                         f"dx={dx:.1f}, dy={dy:.1f}, dist={dist_norm:.3f} | "
                         f"servo0={face_tracker.servo0:.1f}, servo2={face_tracker.servo2:.1f}")
                prev_mode = mode

            # --- Draw visuals ---
            for face in faces:
                draw.draw_face_box(frame, face)

            draw.draw_cross(frame, (frame.shape[1] // 2, frame.shape[0] // 2), color=(200, 200, 200))
            if face_tracker.smooth_center is not None:
                draw.draw_cross(frame, face_tracker.smooth_center, color=(0, 255, 0))
            draw.draw_deadzone(frame)
            draw.draw_dx_dy_lines(frame, face_tracker.smooth_center)
            draw.draw_info_text(frame, dx, dy, dist_norm,
                                face_tracker.servo0, face_tracker.servo2, mode)

            cv2.imshow("Face Tracking Servo", frame)
            if cv2.waitKey(1) & 0xFF in [27, ord("q")]:
                log.info("Exit signal received (ESC/Q)")
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()
        log.info("Face Tracker stopped")

if __name__ == "__main__":
    main()