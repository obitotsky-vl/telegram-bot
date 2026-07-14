from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def language_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
         InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")]
    ])

def services_kb(services: list[dict]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for s in services:
        text = f"{s['name']} – {s['price']}₽ ({s['duration_minutes']} мин)"
        builder.add(InlineKeyboardButton(
            text=text,
            callback_data=f"svc_{s['id']}"
        ))
    builder.adjust(1)
    return builder.as_markup()

def slots_kb(slots: list[dict]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for slot in slots:
        start = slot['start_time']
        end = slot['end_time']
        text = f"{start} - {end}"
        builder.add(InlineKeyboardButton(
            text=text,
            callback_data=f"slot_{slot['id']}"
        ))
    builder.adjust(1)
    return builder.as_markup()