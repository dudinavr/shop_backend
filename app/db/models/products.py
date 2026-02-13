from typing import TYPE_CHECKING

from sqlalchemy import String, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import ModelBase, PrimaryKeyIntColumn

if TYPE_CHECKING:
    from .categories import Category
    from .orders import OrderItem


class Product(ModelBase):
    __tablename__ = "products"

    id: Mapped[PrimaryKeyIntColumn]
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    price: Mapped[int] = mapped_column(nullable=False)
    amount: Mapped[int] = mapped_column(nullable=True)

    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    category: Mapped["Category"] = relationship(back_populates="products")

    order_items: Mapped[list["OrderItem"]] = relationship(back_populates="product")
