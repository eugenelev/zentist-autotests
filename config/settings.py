"""Настройки из переменных окружения (.env или CI)."""
import os
from pathlib import Path

from dotenv import load_dotenv

# Загружаем .env из корня проекта (если есть)
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)


def get(key: str, default: str = "") -> str:
    return os.environ.get(key, default).strip()


BASE_URL = get("BASE_URL") or "https://the-internet.herokuapp.com"
LOGIN = get("LOGIN", "tomsmith")
PASSWORD = get("PASSWORD", "SuperSecretPassword!")
HEADLESS = get("HEADLESS", "true").lower() in ("true", "1", "yes")
BROWSER = get("BROWSER", "chromium")
