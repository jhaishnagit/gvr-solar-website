from sqlalchemy import select, insert, update, delete
from .models import db, table

def rows(name, *conditions, limit=100, offset=0):
    t = table(name)
    query = select(t).where(*conditions).order_by(list(t.primary_key.columns)[0].desc()).limit(limit).offset(offset)
    return [dict(r) for r in db.session.execute(query).mappings()]

def one(name, *conditions):
    result = rows(name, *conditions, limit=1)
    return result[0] if result else None

def create(name, data):
    t = table(name)
    return dict(db.session.execute(insert(t).values(**data).returning(t)).mappings().one())

def change(name, key, data):
    t = table(name)
    return db.session.execute(update(t).where(list(t.primary_key.columns)[0] == key).values(**data)).rowcount

def remove(name, key):
    t = table(name)
    return db.session.execute(delete(t).where(list(t.primary_key.columns)[0] == key)).rowcount
