from collections.abc import Sequence
from typing import TypeVar, Generic

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

M = TypeVar("M")


class DBRepositoryBase(Generic[M]):
    Model: type
    db_session: AsyncSession

    def __init__(self, db_session: AsyncSession) -> None:
        self.db_session = db_session

    async def all(self) -> Sequence[M]:
        return (await self.db_session.scalars(select(self.Model))).all()

    async def get_by_id(self, obj_id: int) -> M | None:
        return await self.db_session.get(self.Model, obj_id)
