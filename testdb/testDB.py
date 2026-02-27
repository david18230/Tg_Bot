import asyncio

from DB.db import SessionMaker
from Repositories.repositories import get_categories, get_products_by_category, get_product_card


async def test_database():
    async with SessionMaker() as session:
        categories = await get_categories(session)
        print(categories)
        first_category_id = categories[2][0]
        products = await get_products_by_category(session, first_category_id)
        print(products)
        product = products[0][0]
        prod = await get_product_card(session, product)
        print(prod)
if __name__ == '__main__':
    asyncio.run(test_database())