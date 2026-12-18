from dataclasses import dataclass
from services.nbu_api import ExchangeRates

BASE_USD_PRICES: dict[str, int] = {
    "web": 1200,
    "mobile": 1800,
    "uiux": 700,
    "qa": 600,
}

COMPLEXITY_MULTIPLIER: dict[str, tuple[float, str]] = {
    "mvp": (1.0, "2–4"),
    "standard": (1.8, "5–8"),
    "enterprise": (3.2, "10–16"),
}


@dataclass
class EstimateResult:
    service_code: str
    complexity_code: str
    usd: float
    eur: float
    uah: float
    weeks: str


def calculate_estimate(
    service_code: str, complexity_code: str, rates: ExchangeRates
) -> EstimateResult:
    base_usd = BASE_USD_PRICES.get(service_code, 1000)
    multiplier, weeks = COMPLEXITY_MULTIPLIER.get(complexity_code, (1.0, "2–4"))

    usd = round(base_usd * multiplier, 0)
    uah = round(usd * rates.usd_to_uah, 0)
    eur = round(uah / rates.eur_to_uah, 0)

    return EstimateResult(
        service_code=service_code,
        complexity_code=complexity_code,
        usd=usd,
        eur=eur,
        uah=uah,
        weeks=weeks,
    )
