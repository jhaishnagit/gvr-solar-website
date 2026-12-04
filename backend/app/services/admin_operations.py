import uuid
from flask import request, abort
from ..models import db, table
from .. import repositories as r, services as s
from ..config.resources import RESOURCES
from ..utils.http import body, paging
from .media_operations import public_media
from .content_attachments import MAPPINGS, attachments, replace_attachments

def admin(resource, key=None):
    user = s.actor('ADMIN')
    if resource == 'dashboard' and request.method == 'GET' and key is None:
        from sqlalchemy import select, func
        counts = {}
        for key in ('customers', 'projects', 'news', 'reviews', 'services', 'products'):
            name = RESOURCES[key][0]
            counts[key] = db.session.scalar(select(func.count()).select_from(table(name)).where(*s.active(name)))
        for key, kind in (('photos', 'IMAGE'), ('videos', 'VIDEO')):
            name = 'media_files_t'
            counts[key] = db.session.scalar(select(func.count()).select_from(table(name)).where(table(name).c.media_type == kind, *s.active(name)))
        return counts
    if resource not in {'services','categories','products','projects','news-categories','news','gallery','subsidy','customers','reviews','project-media','media'}:
        abort(404)
    name, _ = RESOURCES[resource]
    t = table(name)
    pk = list(t.primary_key.columns)[0]
    if request.method == 'GET':
        rows = r.rows(name, *s.active(name), **paging()) if key is None else [r.get_by_id(name, key, *s.active(name))]
        if key is not None and not rows[0]:
            abort(404)
        if resource == 'gallery':
            for row in rows:
                row['media'] = public_media(row['media_id'])
        if resource in MAPPINGS:
            for row in rows:
                row['attachments'] = attachments(resource, row[pk.name])
        return rows if key is None else rows[0]
    if resource in ('audit', 'enquiry-history') or (resource in ('reviews', 'media') and request.method == 'POST'):
        abort(405)
    payload = body() if request.method != 'DELETE' else {}
    data = s.clean(resource, payload)
    if data.get('publish_status') == 'PUBLISHED' and 'published_at' in t.c:
        data['published_at'] = s.now()
    if resource == 'services' and 'service_name' in data and not str(data['service_name'] or '').strip():
        abort(400, 'Service name is required')
    if request.method == 'POST' and resource in ('services', 'products', 'projects', 'news'):
        import re
        label = data.get({'services':'service_name','products':'product_name','projects':'project_name','news':'title'}[resource], '')
        if not str(label).strip():
            abort(400, 'Name or title is required')
        data.setdefault('slug', (re.sub(r'[^a-z0-9]+', '-', str(label).lower()).strip('-')[:220] or resource) + '-' + uuid.uuid4().hex[:8])
        if resource in ('products','projects'):
            data.setdefault('product_code' if resource == 'products' else 'project_code', uuid.uuid4().hex[:16])
    if resource == 'customers' and 'contact_mobile' in data:
        data['contact_mobile'] = s.mobile(data['contact_mobile'])
    if request.method == 'POST':
        if resource == 'customers':
            data.setdefault('customer_code', uuid.uuid4().hex)
        if resource == 'enquiries':
            data['enquiry_number'] = 'ENQ-' + uuid.uuid4().hex[:16]
        if 'created_by' in t.c:
            data['created_by'] = user['user_id']
        key = r.create(name, data)[pk.name]
    else:
        old = r.one(name, pk == key, *s.active(name))
        if not old:
            abort(404)
        if request.method == 'DELETE':
            if 'deleted_at' in t.c:
                r.change(name, key, {'deleted_at': s.now(), **({'updated_by': user['user_id']} if 'updated_by' in t.c else {})})
            elif 'is_active' in t.c:
                r.change(name, key, {'is_active': False})
            else:
                r.remove(name, key)
            if resource == 'customers' and old.get('user_id'):
                r.change('users_t', old['user_id'], {'account_status': 'INACTIVE'})
        else:
            if 'updated_by' in t.c:
                data['updated_by'] = user['user_id']
            if resource == 'reviews':
                data.update(moderated_by=user['user_id'], moderated_at=s.now())
            if resource == 'enquiries' and data.get('enquiry_status', old['enquiry_status']) != old['enquiry_status']:
                r.create('enquiry_status_history_t', dict(enquiry_id=key, old_status=old['enquiry_status'], new_status=data['enquiry_status'], changed_by=user['user_id'], remarks=data.get('admin_remarks')))
            if data:
                r.change(name, key, data)
    if resource in MAPPINGS and 'media_ids' in payload:
        replace_attachments(resource, key, payload['media_ids'])
    s.audit(user, resource, request.method, key)
    db.session.commit()
    return {'id': key}
