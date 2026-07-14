import asyncio
from aiogram import Bot, Dispatcher
from config import cfg
from middlewares.language import LanguageMiddleware
from routers import setup_routers
from locales import load_locales

async def main():
    load_locales()

    bot = Bot(token=cfg.bot_token)
    dp = Dispatcher()

    dp.message.middleware(LanguageMiddleware())
    dp.callback_query.middleware(LanguageMiddleware())

    router = setup_routers()
    dp.include_router(router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())