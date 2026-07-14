import logging
from aiogram import Router, F, types
from keyboards.inline import services_kb, slots_kb
from services.backend import get_services, get_user, create_booking, get_slots
from locales import get_locale
from config import cfg

logger = logging.getLogger(__name__)
router = Router()

@router.message(F.text.in_(["📅 Записаться", "📅 Book"]))
async def show_services_handler(message: types.Message, lang: str):
    loc = get_locale(lang)
    try:
        services = await get_services()
    except Exception as e:
        logger.error(f"Failed to fetch services: {e}")
        await message.answer(loc["error"])
        return

    if not services:
        await message.answer(loc["no_services"])
        return

    await message.answer(loc["choose_service"], reply_markup=services_kb(services))

@router.callback_query(F.data.startswith("svc_"))
async def pick_service_handler(callback: types.CallbackQuery, lang: str):
    service_id = callback.data.split("_")[1]
    loc = get_locale(lang)
    try:
        slots = await get_slots(cfg.default_branch_id)
    except Exception as e:
        logger.error(f"Failed to fetch slots: {e}")
        await callback.message.answer(loc["error"])
        await callback.answer()
        return

    if not slots:
        await callback.message.answer(loc["no_slots"])
        await callback.answer()
        return

    await callback.message.edit_text(loc["choose_slot"], reply_markup=slots_kb(slots))
    await callback.answer()

@router.callback_query(F.data.startswith("slot_"))
async def book_slot_handler(callback: types.CallbackQuery, lang: str):
    slot_id = callback.data.split("_")[1]
    user_tg_id = str(callback.from_user.id)
    loc = get_locale(lang)

    try:
        user = await get_user(user_tg_id)
        user_uuid = user["id"]

        booking = await create_booking(slot_id, user_uuid, {})
        await callback.message.answer(loc["booking_ok"].format(time=slot_id))
    except Exception as e:
        logger.error(f"Booking failed: {e}")
        await callback.message.answer(loc["booking_fail"])

    await callback.answer()

@router.message(F.text.in_(["📋 Мои записи", "📋 My bookings"]))
async def my_bookings_stub(message: types.Message, lang: str):
    loc = get_locale(lang)
    await message.answer(loc["my_bookings_stub"])