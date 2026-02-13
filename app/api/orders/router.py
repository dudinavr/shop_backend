from fastapi import APIRouter, HTTPException

from app.dependencies import DBSessionDep
from app.db.repositories.orders import OrderRepository, OrderItemRepository
from app.db.repositories.products import ProductRepository
from .schemas import OrderItemDTO, ResponseOrderItemDTO
from app.db.models import OrderItem


order_router = APIRouter(prefix="/orders")


@order_router.post("/order_item", response_model=ResponseOrderItemDTO)
async def api_post_order_item(
    create_order_item_dto: OrderItemDTO, db_session: DBSessionDep
) -> OrderItem:
    db_order = await OrderRepository(db_session).get_by_id(
        create_order_item_dto.order_id
    )
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order item not found")
    db_product = await ProductRepository(db_session).get_by_id(
        create_order_item_dto.product_id
    )
    if db_product is None:
        raise HTTPException(status_code=404, detail="Order item not found")

    order_item_repo = OrderItemRepository(db_session)
    db_order_item = await order_item_repo.get(
        create_order_item_dto.order_id, create_order_item_dto.product_id
    )

    if db_order_item:
        new_amount = db_order_item.amount + create_order_item_dto.amount
        if new_amount > db_product.amount:
            raise HTTPException(status_code=406, detail="Too much amount")

        return await order_item_repo.update_amount(db_order_item, new_amount)

    if create_order_item_dto.amount > db_product.amount:
        raise HTTPException(status_code=406, detail="Too much amount")
    return await order_item_repo.create(create_order_item_dto)
