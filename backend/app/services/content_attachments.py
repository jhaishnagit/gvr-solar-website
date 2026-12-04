from flask import abort
from ..models import table
from .. import repositories as r, services as s
from .media_operations import public_media

MAPPINGS = {'services': 'service', 'products': 'product', 'projects': 'project', 'news': 'news'}

def attachments(resource, key):
    stem = MAPPINGS[resource]
    name = stem + '_media_t'
    t = table(name)
    result = []
    for link in r.rows(name, t.c[stem + '_id'] == key, order_by=[t.c.is_primary.desc(), t.c.display_order.asc()]):
        media = public_media(link['media_id'])
        if media:
            result.append(dict(media, id=link['media_id']))
    return result

def replace_attachments(resource, key, ids):
    if not isinstance(ids, list) or len(ids) > 30 or any(type(x) is not int or x <= 0 for x in ids):
        abort(400, 'Select up to 30 valid media files')
    ids = list(dict.fromkeys(ids))
    for mid in ids:
        if not public_media(mid):
            abort(400, 'Media is unavailable or private')
    stem = MAPPINGS[resource]
    name = stem + '_media_t'
    t = table(name)
    for link in r.rows(name, t.c[stem + '_id'] == key):
        r.remove(name, link[stem + '_media_id'])
    for order, mid in enumerate(ids):
        r.create(name, {stem + '_id': key, 'media_id': mid, 'display_order': order, 'is_primary': order == 0})
