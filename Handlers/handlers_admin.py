from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, InlineKeyboardMarkup, CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession

from Keyboards.admin_keyboards import admin_keyboard
from Repositories.repositories import add_category, get_categories, add_product
from States.states_admin import AdminFSM

router = Router()
@router.message(Command("admin"))
async def cmd_admin(message: Message,state:FSMContext,session:AsyncSession):
    await message.answer(f"Вы попали в админ панель:\n"
                         f"выберите действия",reply_markup=admin_keyboard())
@router.callback_query(F.data=="add_category")
async def add_cat(callback:CallbackQuery,state:FSMContext,session:AsyncSession):
    await callback.message.answer("Введите название категории")
    await state.set_state(AdminFSM.add_category)
@router.message(AdminFSM.add_category)
async def only_add_cat(message:Message,state:FSMContext,session:AsyncSession):
    categor=(message.text or "").strip()
    if len(categor)<3:
        await message.answer("Введи нормально")
        return
    await add_category(session,categor)
    await message.answer("Категория добавлена",reply_markup=admin_keyboard())
    await state.clear()
@router.callback_query(F.data=="add_product")
async def add_cat(callback:CallbackQuery,state:FSMContext,session:AsyncSession):
    await callback.message.answer("Введите наименование продукта")
    await state.set_state(AdminFSM.add_product_name)

@router.message(AdminFSM.add_product_name)
async def only_add_cat(message:Message,state:FSMContext,session:AsyncSession):
    prod_name=(message.text or "").strip()
    if len(prod_name)<3:
        await message.answer("Введи нормально")
        return
    await state.update_data(prod_name=prod_name)
    await message.answer("Введи теперь цену:")
    await state.set_state(AdminFSM.add_product_price)
@router.message(AdminFSM.add_product_price)
async def only_add_cat(message:Message,state:FSMContext,session:AsyncSession):
    prod_price=(message.text or "").strip()
    if not prod_price.isdigit():
        await message.answer("Введи число")
        return
    await state.update_data(prod_price=int(prod_price))
    await message.answer("Введи теперь количество:")
    await state.set_state(AdminFSM.add_product_stock)
@router.message(AdminFSM.add_product_stock)
async def only_add_cat(message:Message,state:FSMContext,session:AsyncSession):
    prod_stock=(message.text or "").strip()
    if not prod_stock.isdigit():
        await message.answer("Введи число")
        return
    await state.update_data(prod_stock=int(prod_stock))
    categories= await get_categories(session)
    text="Введите ID категории:\n"
    for cat_id,name in categories:
        text += f"{cat_id}-{name}\n"
    await message.answer(text)
    await state.set_state(AdminFSM.choosing_category_for_product)

@router.message(AdminFSM.choosing_category_for_product)
async def only_add_cat(message:Message,state:FSMContext,session:AsyncSession):
    data=await state.get_data()
    category=int(message.text)
    await add_product(session,data['prod_name'],data['prod_price'],data['prod_stock'],category)
    await message.answer("Товар добавлен",reply_markup=admin_keyboard())
    await state.clear()

@router.callback_query(F.data=="update_product")
async def add_cat(callback:CallbackQuery,state:FSMContext,session:AsyncSession):
    await callback.message.answer("Введите наименование продукта для изменения")
    await state.set_state(AdminFSM.update_product_name)

@router.message(AdminFSM.add_product_name)
async def only_update_cat(message:Message,state:FSMContext,session:AsyncSession):
    prod_name=(message.text or "").strip()
    if len(prod_name)<3:
        await message.answer("Введи нормально")
        return
    await state.update_data(prod_name=prod_name)
    await message.answer("Введи теперь цену:")
    await state.set_state(AdminFSM.update_product_price)

@router.message(AdminFSM.update_product_price)
async def only_update_cat(message:Message,state:FSMContext,session:AsyncSession):
    prod_price=(message.text or "").strip()
    if not prod_price.isdigit():
        await message.answer("Введи число")
        return
    await state.update_data(prod_price=int(prod_price))
    await message.answer("Введи теперь количество:")
    await state.set_state(AdminFSM.add_product_stock)

@router.message(AdminFSM.update_product_stock)
async def only_update_cat(message:Message,state:FSMContext,session:AsyncSession):
    prod_stock=(message.text or "").strip()
    if not prod_stock.isdigit():
        await message.answer("Введи число")
        return
    await state.update_data(prod_stock=int(prod_stock))
    categories= await get_categories(session)
    text="Введите ID категории:\n"
    for cat_id,name in categories:
        text += f"{cat_id}-{name}\n"
    await message.answer(text)
    await state.set_state(AdminFSM.choosing_category_for_product)

@router.message(AdminFSM.choosing_category_for_product)
async def only_update_cat(message:Message,state:FSMContext,session:AsyncSession):
    data=await state.get_data()
    category=int(message.text)
    await add_product(session,data['prod_name'],data['prod_price'],data['prod_stock'],category)
    await message.answer("Товар добавлен",reply_markup=admin_keyboard())
    await state.clear()