"""Бот студии керамики «Глина и свет»."""

from __future__ import annotations

from vkbottle.bot import Bot, Message

import keyboards
from config import get_token
from services import (
    SERVICES,
    Service,
    format_price_list,
    format_service_card,
    get_service_by_id,
    get_service_by_name,
    normalize_text,
)

GREETING = (
    "Здравствуйте! Это студия керамики «Глина и свет».\n\n"
    "Здесь можно посмотреть услуги и цены, а также связаться с менеджером. "
    "Выберите пункт меню ниже."
)
MANAGER_TEXT = (
    "Напишите нам в сообщения сообщества — менеджер ответит "
    "и поможет выбрать услугу."
)
UNKNOWN_TEXT = "Не понял сообщение. Пожалуйста, выберите пункт меню ниже."

bot = Bot(get_token())


def _is_start(message: Message) -> bool:
    """Проверяет кнопку «Начать» и текстовые команды старта."""
    if normalize_text(message.text) in {"начать", "start", "/start"}:
        return True
    payload = message.get_payload_json()
    return isinstance(payload, dict) and payload.get("command") == "start"


def _selected_service(message: Message) -> Service | None:
    """Определяет услугу по payload кнопки или по названию в тексте."""
    payload = message.get_payload_json()
    if isinstance(payload, dict):
        service = get_service_by_id(payload.get("service_id"))
        if service is not None:
            return service
    return get_service_by_name(message.text)


@bot.on.message(func=_is_start)
async def start_handler(message: Message) -> None:
    """Отправляет приветствие и главное меню."""
    await message.answer(GREETING, keyboard=keyboards.main_menu())


@bot.on.message(func=lambda message: normalize_text(message.text) == "услуги")
async def services_handler(message: Message) -> None:
    """Показывает кнопки со всеми услугами."""
    await message.answer("Выберите услугу:", keyboard=keyboards.services_menu())


@bot.on.message(func=lambda message: _selected_service(message) is not None)
async def service_handler(message: Message) -> None:
    """Показывает описание и цену выбранной услуги."""
    service = _selected_service(message)
    if service is not None:
        await message.answer(
            format_service_card(service),
            keyboard=keyboards.back_to_main(),
        )


@bot.on.message(func=lambda message: normalize_text(message.text) == "прайс-лист")
async def price_list_handler(message: Message) -> None:
    """Отправляет одним сообщением весь прайс-лист."""
    await message.answer(
        format_price_list(SERVICES),
        keyboard=keyboards.main_menu(),
    )


@bot.on.message(
    func=lambda message: normalize_text(message.text) == "связаться с менеджером"
)
async def manager_handler(message: Message) -> None:
    """Подсказывает, как связаться с менеджером сообщества."""
    await message.answer(MANAGER_TEXT, keyboard=keyboards.main_menu())


@bot.on.message(func=lambda message: normalize_text(message.text) == "главное меню")
async def menu_handler(message: Message) -> None:
    """Возвращает пользователя в главное меню."""
    await message.answer("Главное меню:", keyboard=keyboards.main_menu())


@bot.on.message()
async def unknown_handler(message: Message) -> None:
    """Отвечает подсказкой на любое непонятное сообщение."""
    await message.answer(UNKNOWN_TEXT, keyboard=keyboards.main_menu())


def main() -> None:
    """Запускает бота через Long Poll."""
    bot.run()


if __name__ == "__main__":
    main()
