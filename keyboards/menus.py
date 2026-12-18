from typing import Any
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)
from locales.texts import t

SERVICE_CODES = ("web", "mobile", "uiux", "qa")
COMPLEXITY_CODES = ("mvp", "standard", "enterprise")
STATUS_CODES = ("new", "in_progress", "resolved", "rejected")


def main_menu_kb(lang: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=t(lang, "btn_new_request")),
                KeyboardButton(text=t(lang, "btn_my_requests")),
            ],
            [
                KeyboardButton(text=t(lang, "btn_calculator")),
                KeyboardButton(text=t(lang, "btn_services")),
            ],
            [
                KeyboardButton(text=t(lang, "btn_language")),
            ],
        ],
        resize_keyboard=True,
    )


def cancel_kb(lang: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=t(lang, "btn_cancel"))]],
        resize_keyboard=True,
    )


def services_inline_kb(lang: str, prefix: str) -> InlineKeyboardMarkup:
    buttons = [
        [
            InlineKeyboardButton(
                text=t(lang, f"svc_{code}"),
                callback_data=f"{prefix}:{code}",
            )
        ]
        for code in SERVICE_CODES
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def complexity_inline_kb(lang: str, service_code: str) -> InlineKeyboardMarkup:
    buttons = [
        [
            InlineKeyboardButton(
                text=t(lang, f"cmp_{code}"),
                callback_data=f"calc_cmp:{service_code}:{code}",
            )
        ]
        for code in COMPLEXITY_CODES
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def calc_result_kb(lang: str, service_code: str, usd: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_create_from_calc"),
                    callback_data=f"calc_apply:{service_code}:{usd}",
                )
            ]
        ]
    )


def user_requests_kb(lang: str, requests_list: list[dict[str, Any]]) -> InlineKeyboardMarkup:
    rows = []
    for req in requests_list[:20]:
        status_label = t(lang, f"st_{req['status']}")
        title_short = req["title"][:28] + ("…" if len(req["title"]) > 28 else "")
        rows.append(
            [
                InlineKeyboardButton(
                    text=f"#{req['id']} | {title_short} ({status_label})",
                    callback_data=f"req_view:{req['id']}",
                )
            ]
        )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def request_actions_kb(lang: str, req_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_edit_desc"),
                    callback_data=f"req_edit_desc:{req_id}",
                ),
                InlineKeyboardButton(
                    text=t(lang, "btn_edit_budget"),
                    callback_data=f"req_edit_budget:{req_id}",
                ),
            ],
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_delete_req"),
                    callback_data=f"req_del_ask:{req_id}",
                ),
                InlineKeyboardButton(
                    text=t(lang, "btn_back_list"),
                    callback_data="req_list",
                ),
            ],
        ]
    )


def delete_confirm_kb(lang: str, req_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_confirm_yes"),
                    callback_data=f"req_del_yes:{req_id}",
                ),
                InlineKeyboardButton(
                    text=t(lang, "btn_confirm_no"),
                    callback_data=f"req_view:{req_id}",
                ),
            ]
        ]
    )


def admin_panel_kb(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_admin_all_req"),
                    callback_data="adm_all_req",
                )
            ],
            [
                InlineKeyboardButton(
                    text=t(lang, "btn_admin_export_csv"),
                    callback_data="adm_export_csv",
                )
            ],
        ]
    )


def admin_requests_kb(lang: str, requests_list: list[dict[str, Any]]) -> InlineKeyboardMarkup:
    rows = []
    for req in requests_list[:20]:
        status_label = t(lang, f"st_{req['status']}")
        rows.append(
            [
                InlineKeyboardButton(
                    text=f"#{req['id']} [{status_label}] {req['title'][:22]}",
                    callback_data=f"adm_req:{req['id']}",
                )
            ]
        )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def admin_status_kb(lang: str, req_id: int) -> InlineKeyboardMarkup:
    rows = [
        [
            InlineKeyboardButton(
                text=t(lang, f"st_{code}"),
                callback_data=f"adm_set_st:{req_id}:{code}",
            )
        ]
        for code in STATUS_CODES
    ]
    rows.append(
        [
            InlineKeyboardButton(
                text=t(lang, "btn_back_list"),
                callback_data="adm_all_req",
            )
        ]
    )
    return InlineKeyboardMarkup(inline_keyboard=rows)
