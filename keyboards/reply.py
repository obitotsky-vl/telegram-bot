from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from locales import get_locale

def main_menu(user_id: int, lang: str, is_admin: bool) -> ReplyKeyboardMarkup:
    loc = get_locale(lang)
    buttons = [
        [KeyboardButton(text=loc["book_btn"])],
        [KeyboardButton(text=loc["my_bookings_btn"])],
    ]
    if is_admin:
        buttons.append([KeyboardButton(text=loc["admin_btn"])])
    buttons.append([KeyboardButton(text=loc["help_btn"])])
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)

def admin_menu(lang: str) -> ReplyKeyboardMarkup:
    loc = get_locale(lang)
    buttons = [
        [KeyboardButton(text=loc["admin_bookings"])],
        [KeyboardButton(text=loc["admin_notify_btn"])],
        [KeyboardButton(text=loc["back"])],
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)