"""Application settings using Pydantic and dotenv."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # ESP / servo control
    esp_ip: str = "http://192.168.1.20"

    # Tracking parameters
    deadzone: float = 0.03
    speed_factor: float = 5.0
    max_deriv: int = 20
    continue_factor: float = 0.3
    no_face_timeout: int = 10

    # OpenCV parameters
    cam_index: int = 2
    scale_factor: float = 1.2
    min_neighbors: int = 5
    min_face: int = 80
    smooth_alpha: float = 0.2

    # Initial servo positions
    servo0_init: int = 60
    servo2_init: int = 70

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
