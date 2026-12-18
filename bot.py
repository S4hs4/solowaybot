import asyncio
import logging
from aiohttp import web
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config import load_config
from database.db import Database
from handlers import admin, calculator, requests_crud, start
from services.nbu_api import NBUCurrencyService

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


async def start_health_server(port: int) -> web.AppRunner:
    """Легкий HTTP-сервер для health-check перевірок хмарного хостингу Render."""
    app = web.Application()

    async def health(_request: web.Request) -> web.Response:
        return web.json_response({"status": "ok", "service": "soloway-telegram-bot"})

    app.router.add_get("/", health)
    app.router.add_get("/health", health)

    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, host="0.0.0.0", port=port)
    await site.start()
    logger.info("Health-check сервер запущено на порту %s", port)
    return runner


async def main() -> None:
    config = load_config()
    db = Database(config.db_path)
    await db.init()

    nbu_service = NBUCurrencyService()

    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher(storage=MemoryStorage())

    dp["db"] = db
    dp["config"] = config
    dp["nbu_service"] = nbu_service

    dp.include_router(start.router)
    dp.include_router(calculator.router)
    dp.include_router(requests_crud.router)
    dp.include_router(admin.router)

    health_runner = await start_health_server(config.port)
    try:
        logger.info("Soloway Telegram Bot запущено (long polling)...")
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    finally:
        await health_runner.cleanup()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
