import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    admin_ids: tuple[int, ...]
    db_path: str
    port: int


def load_config() -> Config:
    bot_token = os.getenv("BOT_TOKEN", "").strip()
    if not bot_token:
        raise ValueError("Не задано BOT_TOKEN у файлі .env або змінних середовища.")

    raw_admins = os.getenv("ADMIN_IDS", "")
    admin_ids = tuple(
        int(item.strip())
        for item in raw_admins.split(",")
        if item.strip().isdigit()
    )

    db_path = os.getenv("DB_PATH", "soloway_bot.db").strip()
    port = int(os.getenv("PORT", "8080"))

    return Config(
        bot_token=bot_token,
        admin_ids=admin_ids,
        db_path=db_path,
        port=port,
    )
