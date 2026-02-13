from datetime import datetime
from typing import Annotated, Any

from sqlalchemy import DateTime, func
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import DeclarativeBase, mapped_column


class ModelBase(AsyncAttrs, DeclarativeBase):
    def dict(self, exclude_fields: list[str] | None = None) -> dict[str, Any]:
        if exclude_fields is None:
            exclude_fields = []

        return {
            column.name: getattr(self, column.name)
            for column in self.__table__.columns
            if column.name not in exclude_fields
        }


PrimaryKeyIntColumn = Annotated[int, mapped_column(primary_key=True)]

CreatedAtColumn = Annotated[
    datetime,
    mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    ),
]

UpdatedAtColumn = Annotated[
    datetime,
    mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    ),
]
