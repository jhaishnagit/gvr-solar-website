from flask import abort
from ..models import table
from .. import repositories as repo

def customer(user):
    t = table('customer_profiles_t')
    row = repo.one('customer_profiles_t', t.c.user_id == user['user_id'], t.c.deleted_at.is_(None))
    if not row:
        abort(403)
    return row
