from aiogram import Router, F, types
from aiogram.filters import Command
from keyboards.inline import language_kb
from keyboards.reply import main_menu
from locales import get_locale
from config import cfg
from middlewares.language import user_lang

router = Router()

@router.message(Command("start"))
async def start_command(message: types.Message, lang: str):
    loc = get_locale(lang)
    await message.answer(loc["start"], reply_markup=language_kb())

@router.callback_query(F.data.startswith("lang_"))
async def set_language(callback: types.CallbackQuery, lang: str):
    new_lang = callback.data.split("_")[1]
    user_lang[callback.from_user.id] = new_lang
    loc = get_locale(new_lang)
    await callback.message.edit_text(loc["lang_set"])
    is_admin = callback.from_user.id == cfg.admin_chat_id
    await callback.message.answer(loc["menu"], reply_markup=main_menu(callback.from_user.id, new_lang, is_admin))
    await callback.answer()

@router.message(F.text.in_(["⬅️ Назад", "⬅️ Back"]))
async def back_to_main(message: types.Message, lang: str):
    loc = get_locale(lang)
    is_admin = message.from_user.id == cfg.admin_chat_id
    await message.answer(loc["menu"], reply_markup=main_menu(message.from_user.id, lang, is_admin))

@router.message(F.text.in_(["ℹ️ Помощь", "ℹ️ Help"]))
async def help_command(message: types.Message, lang: str):
    loc = get_locale(lang)
    await message.answer(loc["help_text"])