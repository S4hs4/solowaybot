from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from database.db import Database
from handlers.requests_crud import CreateRequestFSM
from keyboards.menus import (
    calc_result_kb,
    cancel_kb,
    complexity_inline_kb,
    services_inline_kb,
)
from locales.texts import all_button_variants, t
from services.estimator import calculate_estimate
from services.nbu_api import NBUCurrencyService

router = Router()


@router.message(F.text.in_(all_button_variants("btn_calculator")))
async def start_calculator(message: Message, db: Database) -> None:
    lang = await db.get_user_lang(message.from_user.id)
    await message.answer(
        t(lang, "calc_choose_service"),
        reply_markup=services_inline_kb(lang, prefix="calc_svc"),
    )


@router.callback_query(F.data.startswith("calc_svc:"))
async def calc_pick_service(callback: CallbackQuery, db: Database) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    service_code = callback.data.split(":")[1]
    await callback.answer()
    await callback.message.edit_text(
        t(lang, "calc_choose_complexity"),
        reply_markup=complexity_inline_kb(lang, service_code),
    )


@router.callback_query(F.data.startswith("calc_cmp:"))
async def calc_show_result(
    callback: CallbackQuery, db: Database, nbu_service: NBUCurrencyService
) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    _, service_code, complexity_code = callback.data.split(":")

    rates = await nbu_service.get_rates()
    estimate = calculate_estimate(service_code, complexity_code, rates)
    fallback_note = t(lang, "calc_fallback_note") if rates.is_fallback else ""

    await callback.answer()
    await callback.message.edit_text(
        t(
            lang,
            "calc_result",
            service=t(lang, f"svc_{service_code}"),
            complexity=t(lang, f"cmp_{complexity_code}"),
            weeks=estimate.weeks,
            usd=estimate.usd,
            eur=estimate.eur,
            uah=estimate.uah,
            rate_date=rates.exchange_date,
            usd_rate=rates.usd_to_uah,
            eur_rate=rates.eur_to_uah,
            fallback_note=fallback_note,
        ),
        reply_markup=calc_result_kb(lang, service_code, int(estimate.usd)),
    )


@router.callback_query(F.data.startswith("calc_apply:"))
async def calc_apply_to_request(
    callback: CallbackQuery, state: FSMContext, db: Database
) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    _, service_code, usd_str = callback.data.split(":")
    await state.clear()
    await state.update_data(preset_service=service_code, preset_budget=int(usd_str))
    await state.set_state(CreateRequestFSM.title)
    await callback.answer()
    await callback.message.answer(
        t(lang, "req_enter_title"), reply_markup=cancel_kb(lang)
    )
