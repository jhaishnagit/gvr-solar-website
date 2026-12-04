import uuid
from flask import abort
from ..models import db, table
from .. import repositories as r, services as s
from ..config.resources import RESOURCES, PUBLIC
from ..utils.http import body, paging
from .media_operations import public_media

def public(resource, key=None):
    media_kind = {'photos': 'IMAGE', 'videos': 'VIDEO'}.get(resource)
    if media_kind:
        resource = 'gallery'
    if resource == 'reviews':
        t = table('customer_reviews_t')
        result = []
        conditions = [t.c.review_status == 'APPROVED', *s.active('customer_reviews_t')]
        if key is not None:
            conditions.append(t.c.review_id == key)
        for row in r.rows('customer_reviews_t', *conditions, **(paging() if key is None else {'limit': 1})):
            result.append({k: row[k] for k in ('review_id', 'rating', 'review_title', 'review_text', 'admin_reply')})
        if key is not None and not result:
            abort(404)
        return result if key is None else result[0]
    if resource not in PUBLIC:
        abort(404)
    name, fields = RESOURCES[resource]
    t = table(name)
    conditions = s.active(name)
    if 'publish_status' in t.c:
        conditions.append(t.c.publish_status == 'PUBLISHED')
    if 'is_active' in t.c:
        conditions.append(t.c.is_active.is_(True))
    if resource == 'gallery':
        m = table('media_files_t')
        media_conditions = [m.c.visibility == 'PUBLIC', m.c.upload_status == 'READY', *s.active('media_files_t')]
        if media_kind:
            media_conditions.append(m.c.media_type == media_kind)
        conditions.append(t.c.media_id.in_(db.select(m.c.media_id).where(*media_conditions)))
    if resource == 'projects':
        conditions.append(t.c.project_status == 'COMPLETED')
    if resource == 'settings':
        conditions.append(t.c.is_public.is_(True))
    if resource == 'sections':
        p = table('website_pages_t')
        conditions.append(t.c.page_id.in_(db.select(p.c.page_id).where(p.c.publish_status == 'PUBLISHED', p.c.deleted_at.is_(None))))
    if key is not None:
        conditions.append(next(iter(t.primary_key.columns)) == key)
    result = []
    options = paging() if key is None else {"limit": 1}
    if resource == "services":
        options["order_by"] = [t.c.display_order.asc(), t.c.service_id.asc()]
    for row in r.rows(name, *conditions, **options):
        item = {k: v for k, v in row.items() if k in fields.split() and k not in ('customer_id', 'admin_remarks', 'installation_address_id')}
        item['id'] = row[list(t.primary_key.columns)[0].name]
        if row.get('media_id'):
            item['media'] = public_media(row['media_id'])
        if resource == 'gallery' and (not item.get('media')):
            continue
        if resource in ('services', 'products', 'projects', 'news'):
            mapping = {'services': 'service', 'products': 'product', 'projects': 'project', 'news': 'news'}[resource]
            mt = table(mapping + '_media_t')
            item['images'] = [m for link in r.rows(mapping + '_media_t', mt.c[mapping + '_id'] == item['id'], order_by=[mt.c.is_primary.desc(), mt.c.display_order.asc()]) if (m := public_media(link['media_id']))]
        result.append(item)
    if key is not None and not result:
        abort(404)
    return result if key is None else result[0]

def enquiry():
    data = body()
    user = s.actor(optional=True)
    customer = s.customer(user) if user and user['role_id'] == s.role('CUSTOMER') else None
    name = str(data.get('customer_name', '')).strip()
    if not name or not data.get('message'):
        abort(400, 'Name and message are required')
    row = r.create('customer_enquiries_t', dict(enquiry_number='ENQ-' + uuid.uuid4().hex[:16], customer_id=customer['customer_id'] if customer else None, customer_name=name, mobile_number=s.mobile(data.get('mobile_number')), email=s.email(data['email']) if data.get('email') else None, enquiry_type=data.get('enquiry_type'), message=str(data['message'])[:5000]))
    db.session.commit()
    return ({'reference': row['enquiry_number']}, 201)
