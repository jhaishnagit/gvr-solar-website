from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData

db = SQLAlchemy()
metadata = MetaData()

def load_models():
    metadata.reflect(bind=db.engine, schema='public')

def table(name):
    return metadata.tables['public.' + name]
