from .base import DBRepositoryBase
from app.db.models import Product


class ProductRepository(DBRepositoryBase[Product]):
    Model = Product

    async def get_by_id(self, product_id: int) -> Product | None:
        return await self.db_session.get(Product, product_id)
