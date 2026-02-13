from typing import TYPE_CHECKING

from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import ModelBase, PrimaryKeyIntColumn

if TYPE_CHECKING:
    from .products import Product


class Category(ModelBase):
    __tablename__ = "categories"

    id: Mapped[PrimaryKeyIntColumn]
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    path: Mapped[str] = mapped_column(String(255), nullable=False, index=True)

    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("categories.id", ondelete="CASCADE"), nullable=True
    )

    parent = relationship(
        "Category", remote_side=lambda: Category.id, back_populates="children"
    )
    children = relationship(
        "Category", back_populates="parent", cascade="all, delete-orphan"
    )

    products: Mapped[list["Product"]] = relationship(back_populates="category")
