from html import escape
from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from database.db import Database
from keyboards.menus import (
    cancel_kb,
    delete_confirm_kb,
    main_menu_kb,
    request_actions_kb,
    services_inline_kb,
    user_requests_kb,
)
from locales.texts import all_button_variants, t

router = Router()


class CreateRequestFSM(StatesGroup):
    title = State()
    service = State()
    description = State()
    budget = State()


class EditRequestFSM(StatesGroup):
    description = State()
    budget = State()


# --- CREATE ---
@router.message(F.text.in_(all_button_variants("btn_new_request")))
async def start_new_request(message: Message, state: FSMContext, db: Database) -> None:
    user = message.from_user
    await db.upsert_user(user.id, user.username, user.full_name)
    lang = await db.get_user_lang(user.id)
    await state.clear()
    await state.set_state(CreateRequestFSM.title)
    await message.answer(t(lang, "req_enter_title"), reply_markup=cancel_kb(lang))


@router.message(CreateRequestFSM.title)
async def process_title(message: Message, state: FSMContext, db: Database) -> None:
    lang = await db.get_user_lang(message.from_user.id)
    title = (message.text or "").strip()
    if len(title) < 3 or len(title) > 100:
        await message.answer(t(lang, "req_title_invalid"))
        return

    data = await state.get_data()
    await state.update_data(title=title)

    if data.get("preset_service"):
        await state.update_data(service_code=data["preset_service"])
        await state.set_state(CreateRequestFSM.description)
        await message.answer(t(lang, "req_enter_desc"), reply_markup=cancel_kb(lang))
        return

    await state.set_state(CreateRequestFSM.service)
    await message.answer(
        t(lang, "req_choose_service"),
        reply_markup=services_inline_kb(lang, prefix="req_svc"),
    )


@router.callback_query(CreateRequestFSM.service, F.data.startswith("req_svc:"))
async def process_service(callback: CallbackQuery, state: FSMContext, db: Database) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    service_code = callback.data.split(":")[1]
    await state.update_data(service_code=service_code)
    await state.set_state(CreateRequestFSM.description)
    await callback.answer()
    await callback.message.answer(t(lang, "req_enter_desc"), reply_markup=cancel_kb(lang))


@router.message(CreateRequestFSM.description)
async def process_description(message: Message, state: FSMContext, db: Database) -> None:
    lang = await db.get_user_lang(message.from_user.id)
    desc = (message.text or "").strip()
    if len(desc) < 10:
        await message.answer(t(lang, "req_desc_invalid"))
        return

    data = await state.get_data()
    await state.update_data(description=desc)

    if data.get("preset_budget"):
        budget = float(data["preset_budget"])
        req_id = await db.create_request(
            user_id=message.from_user.id,
            title=data["title"],
            service_code=data["service_code"],
            description=desc,
            budget_usd=budget,
        )
        await state.clear()
        await message.answer(
            t(
                lang,
                "req_created",
                req_id=req_id,
                title=escape(data["title"]),
                service=t(lang, f"svc_{data['service_code']}"),
                budget=budget,
                status=t(lang, "st_new"),
            ),
            reply_markup=main_menu_kb(lang),
        )
        return

    await state.set_state(CreateRequestFSM.budget)
    await message.answer(t(lang, "req_enter_budget"), reply_markup=cancel_kb(lang))


@router.message(CreateRequestFSM.budget)
async def process_budget(message: Message, state: FSMContext, db: Database) -> None:
    lang = await db.get_user_lang(message.from_user.id)
    raw = (message.text or "").replace(" ", "").replace(",", ".").replace("$", "")
    try:
        budget = float(raw)
        if budget <= 0 or budget > 10_000_000:
            raise ValueError
    except ValueError:
        await message.answer(t(lang, "req_budget_invalid"))
        return

    data = await state.get_data()
    req_id = await db.create_request(
        user_id=message.from_user.id,
        title=data["title"],
        service_code=data["service_code"],
        description=data["description"],
        budget_usd=budget,
    )
    await state.clear()
    await message.answer(
        t(
            lang,
            "req_created",
            req_id=req_id,
            title=escape(data["title"]),
            service=t(lang, f"svc_{data['service_code']}"),
            budget=budget,
            status=t(lang, "st_new"),
        ),
        reply_markup=main_menu_kb(lang),
    )


# --- READ ---
@router.message(F.text.in_(all_button_variants("btn_my_requests")))
async def show_my_requests(message: Message, db: Database) -> None:
    lang = await db.get_user_lang(message.from_user.id)
    reqs = await db.get_user_requests(message.from_user.id)
    if not reqs:
        await message.answer(t(lang, "no_requests"), reply_markup=main_menu_kb(lang))
        return
    await message.answer(
        t(lang, "your_requests_list", count=len(reqs)),
        reply_markup=user_requests_kb(lang, reqs),
    )


@router.callback_query(F.data == "req_list")
async def cb_requests_list(callback: CallbackQuery, db: Database) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    reqs = await db.get_user_requests(callback.from_user.id)
    await callback.answer()
    if not reqs:
        await callback.message.edit_text(t(lang, "no_requests"))
        return
    await callback.message.edit_text(
        t(lang, "your_requests_list", count=len(reqs)),
        reply_markup=user_requests_kb(lang, reqs),
    )


@router.callback_query(F.data.startswith("req_view:"))
async def cb_view_request(callback: CallbackQuery, db: Database) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    req_id = int(callback.data.split(":")[1])
    req = await db.get_request_by_id(req_id)
    await callback.answer()
    if not req or req["user_id"] != callback.from_user.id:
        await callback.message.edit_text(t(lang, "req_not_found"))
        return

    text = t(
        lang,
        "req_details",
        id=req["id"],
        title=escape(req["title"]),
        service=t(lang, f"svc_{req['service_code']}"),
        description=escape(req["description"]),
        budget=req["budget_usd"],
        status=t(lang, f"st_{req['status']}"),
        created_at=req["created_at"],
    )
    await callback.message.edit_text(
        text, reply_markup=request_actions_kb(lang, req["id"])
    )


# --- UPDATE ---
@router.callback_query(F.data.startswith("req_edit_desc:"))
async def cb_edit_desc(callback: CallbackQuery, state: FSMContext, db: Database) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    req_id = int(callback.data.split(":")[1])
    await state.set_state(EditRequestFSM.description)
    await state.update_data(edit_req_id=req_id)
    await callback.answer()
    await callback.message.answer(
        t(lang, "edit_desc_prompt", req_id=req_id), reply_markup=cancel_kb(lang)
    )


@router.message(EditRequestFSM.description)
async def process_edit_desc(message: Message, state: FSMContext, db: Database) -> None:
    lang = await db.get_user_lang(message.from_user.id)
    new_desc = (message.text or "").strip()
    if len(new_desc) < 10:
        await message.answer(t(lang, "req_desc_invalid"))
        return

    data = await state.get_data()
    req_id = data["edit_req_id"]
    updated = await db.update_request_description(req_id, message.from_user.id, new_desc)
    await state.clear()
    key = "edit_desc_done" if updated else "req_not_found"
    await message.answer(t(lang, key, req_id=req_id), reply_markup=main_menu_kb(lang))


@router.callback_query(F.data.startswith("req_edit_budget:"))
async def cb_edit_budget(callback: CallbackQuery, state: FSMContext, db: Database) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    req_id = int(callback.data.split(":")[1])
    await state.set_state(EditRequestFSM.budget)
    await state.update_data(edit_req_id=req_id)
    await callback.answer()
    await callback.message.answer(
        t(lang, "edit_budget_prompt", req_id=req_id), reply_markup=cancel_kb(lang)
    )


@router.message(EditRequestFSM.budget)
async def process_edit_budget(message: Message, state: FSMContext, db: Database) -> None:
    lang = await db.get_user_lang(message.from_user.id)
    raw = (message.text or "").replace(" ", "").replace(",", ".").replace("$", "")
    try:
        budget = float(raw)
        if budget <= 0 or budget > 10_000_000:
            raise ValueError
    except ValueError:
        await message.answer(t(lang, "req_budget_invalid"))
        return

    data = await state.get_data()
    req_id = data["edit_req_id"]
    updated = await db.update_request_budget(req_id, message.from_user.id, budget)
    await state.clear()
    key = "edit_budget_done" if updated else "req_not_found"
    await message.answer(t(lang, key, req_id=req_id), reply_markup=main_menu_kb(lang))


# --- DELETE ---
@router.callback_query(F.data.startswith("req_del_ask:"))
async def cb_delete_ask(callback: CallbackQuery, db: Database) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    req_id = int(callback.data.split(":")[1])
    await callback.answer()
    await callback.message.edit_text(
        t(lang, "delete_confirm", req_id=req_id),
        reply_markup=delete_confirm_kb(lang, req_id),
    )


@router.callback_query(F.data.startswith("req_del_yes:"))
async def cb_delete_yes(callback: CallbackQuery, db: Database) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    req_id = int(callback.data.split(":")[1])
    deleted = await db.delete_request(req_id, callback.from_user.id)
    await callback.answer()
    key = "req_deleted" if deleted else "req_not_found"
    await callback.message.edit_text(t(lang, key, req_id=req_id))
