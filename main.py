import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, FSInputFile

from DB.db import init_db, create_all_tables, SessionMaker
from DB.middleware_db import DBSessionMiddleware
from Handlers.handlers_shop import router
from Handlers.handlers_admin import router as admin_router

logging.basicConfig(level=logging.DEBUG)
TOKEN = "8169633684:AAEOedErlEdDoTeYPgk7_6qUDO-XiYxdzvw"
dp = Dispatcher()
# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Вы попали в бот магаз")
# Run the bot
async def main() -> None:
    # await init_db(drop=False)
    # await create_all_tables(SessionMaker)
    dp.update.middleware(DBSessionMiddleware())
    dp.include_router(admin_router)
    dp.include_router(router)
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
