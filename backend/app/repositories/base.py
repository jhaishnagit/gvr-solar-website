from sqlalchemy import select, insert, update, delete
from ..models import db


class BaseRepository:
    model = None

    @property
    def table(self):
        return self.model.__table__

    @property
    def pk(self):
        return next(iter(self.table.primary_key.columns))

    def get_all(self, *conditions, limit=100, offset=0, order_by=None):
        query = select(self.table).where(*conditions).order_by(*(order_by if order_by is not None else [self.pk.desc()])).limit(limit).offset(offset)
        return [dict(row) for row in db.session.execute(query).mappings()]

    def get_by_id(self, key, *conditions):
        return self.find_one(self.pk == key, *conditions)

    def find_one(self, *conditions):
        rows = self.get_all(*conditions, limit=1)
        return rows[0] if rows else None

    def create(self, data):
        return dict(db.session.execute(insert(self.table).values(**data).returning(self.table)).mappings().one())

    def update_by_id(self, key, data, *conditions):
        if not data:
            return 0
        return db.session.execute(update(self.table).where(self.pk == key, *conditions).values(**data)).rowcount

    def delete_by_id(self, key, *conditions):
        return db.session.execute(delete(self.table).where(self.pk == key, *conditions)).rowcount
