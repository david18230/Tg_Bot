from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def admin_keyboard():
    kb = InlineKeyboardBuilder()
    kb.row(InlineKeyboardButton(text = "Добавить категорию", callback_data = "add_category"))
    kb.row(InlineKeyboardButton(text = "Добавить товар", callback_data = "add_product"),
     InlineKeyboardButton(text = "Изменить товар", callback_data = "update_product"))
    return kb.as_markup()