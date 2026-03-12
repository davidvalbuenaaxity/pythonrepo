from fastapi import Depends, FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from .crud import create_order, get_orders
from .database import AsyncSessionLocal, engine
from .models import Base
from .schemas import OrderCreate, OrderOut

app = FastAPI()


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.on_event("startup")
async def startup():
    await init_db()


async def get_db():

    async with AsyncSessionLocal() as session:
        yield session


@app.post("/orders", response_model=OrderOut)
async def create_order_endpoint(order: OrderCreate, db: AsyncSession = Depends(get_db)):

    return await create_order(db, order.product, order.quantity)


@app.get("/orders", response_model=list[OrderOut])
async def list_orders(db: AsyncSession = Depends(get_db)):

    return await get_orders(db)
