from flask import request, abort
from ..models import db, table
from .. import repositories as r, services as s
from ..config.resources import RESOURCES
from ..utils.http import body, paging

def customer(resource, key=None):
    user = s.actor('CUSTOMER')
    profile = s.customer(user)
    cid = profile['customer_id']
    if resource == 'profile':
        if key is not None:
            abort(404)
        if request.method == 'GET':
            return {k: profile[k] for k in ('customer_name', 'contact_email', 'contact_mobile', 'alternate_mobile', 'business_name')}
        if request.method != 'PATCH':
            abort(405)
        data = {k: v for k, v in body().items() if k in ('customer_name', 'alternate_mobile', 'business_name')}
        if data:
            r.change('customer_profiles_t', cid, data)
        db.session.commit()
        return {'ok': True}
    if resource not in ('addresses', 'reviews', 'projects', 'enquiries'):
        abort(404)
    name = RESOURCES[resource][0]
    t = table(name)
    pk = list(t.primary_key.columns)[0]
    if request.method == 'GET':
        if key is None:
            return r.rows(name, t.c.customer_id == cid, *s.active(name), **paging())
        row = r.get_by_id(name, key, t.c.customer_id == cid, *s.active(name))
        if not row:
            abort(404)
        return row
    if resource not in ('addresses', 'reviews'):
        abort(405)
    data = body() if request.method != 'DELETE' else {}
    data = {k: v for k, v in data.items() if k in (('rating', 'review_title', 'review_text') if resource == 'reviews' else RESOURCES['addresses'][1].split()) and k != 'customer_id'}
    if resource == 'reviews':
        data.update(review_status='PENDING', admin_reply=None)
    if request.method == 'POST':
        r.create(name, dict(data, customer_id=cid))
    else:
        if not r.one(name, pk == key, t.c.customer_id == cid, *s.active(name)):
            abort(404)
        r.change(name, key, {'deleted_at': s.now()} if request.method == 'DELETE' else data)
    db.session.commit()
    return {'ok': True}
