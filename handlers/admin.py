import csv
import io
from datetime import datetime
from html import escape

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import BufferedInputFile, CallbackQuery, Message

from config import Config
from database.db import Database
from keyboards.menus import admin_panel_kb, admin_requests_kb, admin_status_kb
from locales.texts import t

router = Router()


def _is_admin(user_id: int, config: Config) -> bool:
    return user_id in config.admin_ids


@router.message(Command("admin"))
async def cmd_admin(message: Message, db: Database, config: Config) -> None:
    lang = await db.get_user_lang(message.from_user.id)
    if not _is_admin(message.from_user.id, config):
        await message.answer(t(lang, "admin_denied"))
        return

    users_count = await db.count_users()
    req_count = await db.count_requests()
    await message.answer(
        t(lang, "admin_panel", users_count=users_count, req_count=req_count),
        reply_markup=admin_panel_kb(lang),
    )


@router.callback_query(F.data == "adm_all_req")
async def cb_admin_all_requests(
    callback: CallbackQuery, db: Database, config: Config
) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    if not _is_admin(callback.from_user.id, config):
        await callback.answer("Access denied", show_alert=True)
        return

    reqs = await db.get_all_requests()
    await callback.answer()
    if not reqs:
        await callback.message.edit_text(t(lang, "admin_no_requests"))
        return
    await callback.message.edit_text(
        t(lang, "admin_requests_header", count=len(reqs)),
        reply_markup=admin_requests_kb(lang, reqs),
    )


@router.callback_query(F.data.startswith("adm_req:"))
async def cb_admin_view_request(
    callback: CallbackQuery, db: Database, config: Config
) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    if not _is_admin(callback.from_user.id, config):
        await callback.answer("Access denied", show_alert=True)
        return

    req_id = int(callback.data.split(":")[1])
    req = await db.get_request_by_id(req_id)
    await callback.answer()
    if not req:
        await callback.message.edit_text(t(lang, "req_not_found"))
        return

    client_label = escape(req.get("full_name") or str(req["user_id"]))
    text = (
        f"<b>Клієнт:</b> {client_label}\n"
        + t(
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
    )
    await callback.message.edit_text(
        text, reply_markup=admin_status_kb(lang, req["id"])
    )


@router.callback_query(F.data.startswith("adm_set_st:"))
async def cb_admin_set_status(
    callback: CallbackQuery, db: Database, config: Config
) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    if not _is_admin(callback.from_user.id, config):
        await callback.answer("Access denied", show_alert=True)
        return

    _, req_id_str, new_status = callback.data.split(":")
    req_id = int(req_id_str)
    await db.update_request_status(req_id, new_status)
    await callback.answer()
    await callback.message.edit_text(
        t(lang, "admin_status_updated", req_id=req_id, status=t(lang, f"st_{new_status}")),
        reply_markup=admin_panel_kb(lang),
    )


@router.callback_query(F.data == "adm_export_csv")
async def cb_admin_export_csv(
    callback: CallbackQuery, db: Database, config: Config
) -> None:
    lang = await db.get_user_lang(callback.from_user.id)
    if not _is_admin(callback.from_user.id, config):
        await callback.answer("Access denied", show_alert=True)
        return

    reqs = await db.get_all_requests()
    await callback.answer()
    if not reqs:
        await callback.message.answer(t(lang, "admin_no_requests"))
        return

    buffer = io.StringIO()
    writer = csv.writer(buffer, delimiter=";")
    writer.writerow(
        ["ID", "Client", "Username", "Title", "Service", "Budget_USD", "Status", "Created_At", "Description"]
    )
    for r in reqs:
        writer.writerow(
            [
                r["id"],
                r.get("full_name", ""),
                r.get("username", "") or "",
                r["title"],
                r["service_code"],
                r["budget_usd"],
                r["status"],
                r["created_at"],
                r["description"],
            ]
        )

    csv_bytes = ("\ufeff" + buffer.getvalue()).encode("utf-8")
    now_str = datetime.now().strftime("%Y-%m-%d_%H-%M")
    document = BufferedInputFile(csv_bytes, filename=f"soloway_requests_{now_str}.csv")
    await callback.message.answer_document(
        document=document,
        caption=t(lang, "admin_csv_caption", dt=now_str.replace("_", " "), count=len(reqs)),
    )
