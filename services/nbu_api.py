import logging
import time
from dataclasses import dataclass
from typing import Optional
import aiohttp

NBU_EXCHANGE_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
CACHE_TTL_SECONDS = 3600

logger = logging.getLogger(__name__)


@dataclass
class ExchangeRates:
    usd_to_uah: float
    eur_to_uah: float
    exchange_date: str
    is_fallback: bool = False


class NBUCurrencyService:
    """Інтеграція з відкритим REST API Національного банку України з кешуванням."""

    def __init__(self) -> None:
        self._cached: Optional[ExchangeRates] = None
        self._cached_at: float = 0.0

    async def get_rates(self) -> ExchangeRates:
        now = time.monotonic()
        if self._cached and (now - self._cached_at) < CACHE_TTL_SECONDS:
            return self._cached

        try:
            timeout = aiohttp.ClientTimeout(total=6)
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.get(NBU_EXCHANGE_URL) as response:
                    response.raise_for_status()
                    data = await response.json()

            usd_rate = None
            eur_rate = None
            rate_date = ""

            for item in data:
                code = item.get("cc")
                if code == "USD":
                    usd_rate = float(item["rate"])
                    rate_date = item.get("exchangedate", "")
                elif code == "EUR":
                    eur_rate = float(item["rate"])

            if usd_rate and eur_rate:
                self._cached = ExchangeRates(
                    usd_to_uah=usd_rate,
                    eur_to_uah=eur_rate,
                    exchange_date=rate_date or "сьогодні",
                    is_fallback=False,
                )
                self._cached_at = now
                return self._cached
        except Exception as exc:
            logger.warning("Помилка звернення до API НБУ: %s", exc)

        return ExchangeRates(
            usd_to_uah=41.50,
            eur_to_uah=45.00,
            exchange_date="резерв",
            is_fallback=True,
        )
