"""Клавиатуры бота студии «Глина и свет»."""

from __future__ import annotations

import json

from vkbottle import Keyboard, KeyboardButtonColor, Text

from services import SERVICES


def _main_menu() -> str:
    """Создаёт клавиатуру главного меню."""
    return (
        Keyboard(one_time=False, inline=False)
        .add(Text("Услуги"), color=KeyboardButtonColor.PRIMARY)
        .add(Text("Прайс-лист"), color=KeyboardButtonColor.PRIMARY)
        .row()
        .add(Text("Связаться с менеджером"), color=KeyboardButtonColor.POSITIVE)
        .get_json()
    )


def _services_menu() -> str:
    """Создаёт клавиатуру со списком услуг и кнопкой возврата."""
    keyboard = Keyboard(one_time=False, inline=False)
    for service in SERVICES:
        keyboard.add(
            Text(
                service["name"],
                payload=json.dumps({"service_id": service["id"]}),
            ),
            color=KeyboardButtonColor.PRIMARY,
        ).row()
    keyboard.add(Text("Главное меню"), color=KeyboardButtonColor.SECONDARY)
    return keyboard.get_json()


def _back_to_main() -> str:
    """Создаёт клавиатуру с одной кнопкой «Главное меню»."""
    return (
        Keyboard(one_time=False, inline=False)
        .add(Text("Главное меню"), color=KeyboardButtonColor.SECONDARY)
        .get_json()
    )


MAIN_MENU = _main_menu()
SERVICES_MENU = _services_menu()
BACK_TO_MAIN = _back_to_main()


def main_menu() -> str:
    """Возвращает клавиатуру главного меню."""
    return MAIN_MENU


def services_menu() -> str:
    """Возвращает клавиатуру со списком услуг."""
    return SERVICES_MENU


def back_to_main() -> str:
    """Возвращает клавиатуру с кнопкой «Главное меню»."""
    return BACK_TO_MAIN
