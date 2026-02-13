from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, relationship

from .base import ModelBase, PrimaryKeyIntColumn

if TYPE_CHECKING:
    from .orders import Order


class Client(ModelBase):
    __tablename__ = "clients"

    id: Mapped[PrimaryKeyIntColumn]
    name: Mapped[str]
    address: Mapped[str]

    orders: Mapped[list["Order"]] = relationship(back_populates="client")
