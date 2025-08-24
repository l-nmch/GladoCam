"""Servo control module (via ESP HTTP POST)."""

import requests
from .settings import settings


def move_servo(servo: int, angle: int) -> None:
    """
    Send a position command to a servo.

    Args:
        servo (int): Servo number (0 or 2).
        angle (int): Target angle [0-180].
    """
    angle = max(0, min(180, angle))
    url = f"{settings.esp_ip}/position"
    payload = {"servo": servo, "angle": angle}

    try:
        requests.post(url, json=payload, timeout=0.2)
    except requests.exceptions.RequestException:
        # Ignore connection errors (ESP may be unreachable)
        pass
