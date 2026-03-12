from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Order


async def create_order(db: AsyncSession, product: str, quantity: int) -> Order:

    order = Order(product=product, quantity=quantity)

    db.add(order)

    await db.commit()

    await db.refresh(order)

    return order


async def get_orders(db: AsyncSession):

    result = await db.execute(select(Order))

    return result.scalars().all()
