import logging
from aiogram import Router, F, types
from aiogram.filters import Command
from keyboards.reply import admin_menu, main_menu
from services.backend import send_notification
from locales import get_locale
from config import cfg

logger = logging.getLogger(__name__)
router = Router()

def is_admin(user_id: int) -> bool:
    return user_id == cfg.admin_chat_id

@router.message(F.text.in_(["⚙️ Админка", "⚙️ Admin"]))
async def open_admin_menu(message: types.Message, lang: str):
    if not is_admin(message.from_user.id):
        return
    loc = get_locale(lang)
    await message.answer(loc["admin_menu"], reply_markup=admin_menu(lang))

@router.message(F.text.in_(["📋 Все записи (заглушка)", "📋 All bookings (stub)"]))
async def admin_bookings_stub_handler(message: types.Message, lang: str):
    if not is_admin(message.from_user.id):
        return
    loc = get_locale(lang)
    await message.answer(loc["admin_bookings_stub"])

@router.message(Command("notify"))
async def notify_command(message: types.Message, lang: str):
    if not is_admin(message.from_user.id):
        return
    loc = get_locale(lang)
    text = message.text.partition(" ")[2].strip()
    if not text:
        await message.answer("Используйте: /notify <текст уведомления>")
        return
    try:
        await send_notification(str(cfg.admin_chat_id), text)
        await message.answer(loc["notify_sent"])
    except Exception as e:
        logger.error(f"Notification failed: {e}")
        await message.answer(loc["notify_fail"])