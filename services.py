"""Загрузка и форматирование каталога услуг."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from config import SERVICES_FILE

Service = dict[str, Any]
REQUIRED_FIELDS = ("id", "name", "price", "description")


def load_services(path: Path = SERVICES_FILE) -> list[Service]:
    """Загружает услуги из JSON и проверяет обязательные поля."""
    try:
        with path.open(encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError as error:
        raise RuntimeError(f"Не найден файл каталога: {path.name}") from error
    except json.JSONDecodeError as error:
        raise RuntimeError(f"Файл {path.name} содержит некорректный JSON.") from error

    if not isinstance(data, list) or not data:
        raise RuntimeError(f"Файл {path.name} должен содержать непустой список услуг.")

    for service in data:
        if not isinstance(service, dict) or any(
            field not in service for field in REQUIRED_FIELDS
        ):
            raise RuntimeError(
                f"В {path.name} у каждой услуги должны быть поля: "
                f"{', '.join(REQUIRED_FIELDS)}."
            )
        if not isinstance(service["price"], int) or service["price"] <= 0:
            raise RuntimeError(
                f"В {path.name} цена услуги должна быть положительным числом."
            )

    return data


SERVICES = load_services()


def format_price(price: int) -> str:
    """Форматирует цену в виде «2 500 руб.»."""
    return f"{price:,}".replace(",", " ") + " руб."


def format_service_card(service: Service) -> str:
    """Собирает текст карточки услуги с описанием и ценой."""
    return (
        f"{service['name']}\n\n"
        f"{service['description']}\n\n"
        f"Стоимость: {format_price(service['price'])}"
    )


def format_price_list(services: list[Service]) -> str:
    """Собирает одним текстом прайс-лист по всем услугам."""
    lines = ["Прайс-лист студии «Глина и свет»", ""]
    lines.extend(
        f"• {service['name']} — {format_price(service['price'])}"
        for service in services
    )
    return "\n".join(lines)


def normalize_text(text: str | None) -> str:
    """Убирает лишние пробелы и приводит текст к нижнему регистру."""
    return " ".join((text or "").split()).lower()


def get_service_by_name(text: str | None) -> Service | None:
    """Ищет услугу по названию без учёта регистра."""
    normalized = normalize_text(text)
    if not normalized:
        return None
    for service in SERVICES:
        if normalize_text(service["name"]) == normalized:
            return service
    return None


def get_service_by_id(service_id: str | None) -> Service | None:
    """Ищет услугу по идентификатору из payload кнопки."""
    if not service_id:
        return None
    for service in SERVICES:
        if service["id"] == service_id:
            return service
    return None
