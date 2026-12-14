"""Настройки бота студии «Глина и свет»."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"
SERVICES_FILE = BASE_DIR / "services.json"

load_dotenv(ENV_FILE)


def get_token() -> str:
    """Читает токен сообщества из переменной окружения VK_TOKEN."""
    token = os.getenv("VK_TOKEN", "").strip()
    if not token:
        raise RuntimeError(
            "Не найден VK_TOKEN. Скопируйте .env.example в .env "
            "и укажите токен сообщества."
        )
    return token
