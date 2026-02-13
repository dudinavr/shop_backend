from sqlalchemy import select

from .base import DBRepositoryBase
from app.db.models import OrderItem, Order
from app.api.orders.schemas import OrderItemDTO


class OrderRepository(DBRepositoryBase[Order]):
    Model = Order

    async def get_by_id(self, order_id: int) -> Order | None:
        return await self.db_session.get(Order, order_id)


class OrderItemRepository(DBRepositoryBase[OrderItem]):
    Model = OrderItem

    async def get(self, order_id: int, product_id: int) -> OrderItem | None:
        query = select(OrderItem).where(
            OrderItem.order_id == order_id, OrderItem.product_id == product_id
        )
        result = await self.db_session.execute(query)
        return result.scalars().first()

    async def create(self, create_order_item: OrderItemDTO) -> OrderItem:
        db_order_item = OrderItem(**create_order_item.model_dump())
        self.db_session.add(db_order_item)
        await self.db_session.commit()
        await self.db_session.refresh(db_order_item)
        return db_order_item

    async def update_amount(self, order_item: OrderItem, new_amount: int) -> OrderItem:
        order_item.amount = new_amount
        await self.db_session.commit()
        await self.db_session.refresh(order_item)
        return order_item
