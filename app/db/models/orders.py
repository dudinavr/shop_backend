from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import ModelBase, PrimaryKeyIntColumn, CreatedAtColumn
from .products import Product

if TYPE_CHECKING:
    from .clients import Client
    from .products import Product


class Order(ModelBase):
    __tablename__ = "orders"

    id: Mapped[PrimaryKeyIntColumn]
    created_at: Mapped[CreatedAtColumn]
    total_amount: Mapped[float]

    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"), nullable=False)
    client: Mapped["Client"] = relationship(back_populates="orders")

    order_items: Mapped[list["OrderItem"]] = relationship(back_populates="order")


class OrderItem(ModelBase):
    __tablename__ = "order_items"

    id: Mapped[PrimaryKeyIntColumn]
    created_at: Mapped[CreatedAtColumn]
    amount: Mapped[int]

    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), nullable=False)
    product: Mapped["Product"] = relationship(back_populates="order_items")

    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"), nullable=False)
    order: Mapped["Order"] = relationship(back_populates="order_items")
