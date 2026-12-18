from aiogram import F, Router
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from database.db import Database
from keyboards.menus import main_menu_kb
from locales.texts import all_button_variants, t

router = Router()


@router.message(StateFilter("*"), CommandStart())
async def cmd_start(message: Message, state: FSMContext, db: Database) -> None:
    await state.clear()
    user = message.from_user
    await db.upsert_user(user.id, user.username, user.full_name)
    lang = await db.get_user_lang(user.id)
    await message.answer(t(lang, "welcome"), reply_markup=main_menu_kb(lang))


@router.message(StateFilter("*"), Command("menu"))
async def cmd_menu(message: Message, state: FSMContext, db: Database) -> None:
    await state.clear()
    lang = await db.get_user_lang(message.from_user.id)
    await message.answer(t(lang, "welcome"), reply_markup=main_menu_kb(lang))


@router.message(StateFilter("*"), Command("help"))
async def cmd_help(message: Message, db: Database) -> None:
    lang = await db.get_user_lang(message.from_user.id)
    await message.answer(t(lang, "help"), reply_markup=main_menu_kb(lang))


@router.message(StateFilter("*"), Command("cancel"))
@router.message(StateFilter("*"), F.text.in_(all_button_variants("btn_cancel")))
async def cmd_cancel(message: Message, state: FSMContext, db: Database) -> None:
    await state.clear()
    lang = await db.get_user_lang(message.from_user.id)
    await message.answer(t(lang, "action_cancelled"), reply_markup=main_menu_kb(lang))


@router.message(F.text.in_(all_button_variants("btn_services")))
async def show_services(message: Message, state: FSMContext, db: Database) -> None:
    await state.clear()
    lang = await db.get_user_lang(message.from_user.id)
    await message.answer(t(lang, "services_info"), reply_markup=main_menu_kb(lang))


@router.message(F.text.in_(all_button_variants("btn_language")))
async def switch_language(message: Message, state: FSMContext, db: Database) -> None:
    await state.clear()
    user = message.from_user
    await db.upsert_user(user.id, user.username, user.full_name)
    new_lang = await db.toggle_user_lang(user.id)
    await message.answer(t(new_lang, "lang_changed"), reply_markup=main_menu_kb(new_lang))
