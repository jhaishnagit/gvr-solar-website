from importlib import import_module
from functools import lru_cache


@lru_cache(maxsize=None)
def service(name):
    stem = name[:-2]
    cls = ''.join(part.title() for part in stem.split('_')) + 'Service'
    return getattr(import_module('..services.' + stem + '_service', __package__), cls)()


def rows(name, *conditions, **paging):
    return service(name).get_all(*conditions, **paging)


def one(name, *conditions):
    return service(name).find_one(*conditions)


def get_by_id(name, key, *conditions):
    return service(name).get_by_id(key, *conditions)


def create(name, data):
    return service(name).create(data)


def change(name, key, data):
    return service(name).update_by_id(key, data)


def remove(name, key):
    return service(name).delete_by_id(key)
