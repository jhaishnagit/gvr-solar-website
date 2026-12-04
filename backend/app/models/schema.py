from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect

db = SQLAlchemy()

def table(name):
    return db.metadata.tables['public.' + name]

def load_models():
    inspector = inspect(db.engine)
    for model_table in db.metadata.tables.values():
        actual = {column['name'] for column in inspector.get_columns(model_table.name, schema='public')}
        expected = set(model_table.c.keys())
        if not expected <= actual:
            raise RuntimeError(f'Schema mismatch in {model_table.name}: {expected - actual}')
