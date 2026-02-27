from aiogram.fsm.state import StatesGroup, State


class AdminFSM(StatesGroup):
    add_category = State()
    add_product_name = State()
    add_product_price = State()
    add_product_stock = State()
    add_product_category_id = State()
    choosing_category_for_product = State()
    update_product_name = State()
    update_product_price = State()
    update_product_stock = State()



