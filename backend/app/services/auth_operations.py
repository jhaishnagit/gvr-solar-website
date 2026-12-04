import hashlib
from flask import abort
from sqlalchemy import update
from ..models import db, table
from .. import repositories as r, services as s
from ..utils.http import body

def register():
    return ({'id': s.register(body())}, 201)

def login():
    return s.login(body(), 'CUSTOMER')

def admin_login():
    return s.login(body(), 'ADMIN')

def logout():
    from flask_jwt_extended import get_jwt
    s.actor()
    r.change('auth_sessions_t', get_jwt()['sid'], {'revoked_at': s.now()})
    db.session.commit()
    return {'ok': True}

def forgot():
    s.reset_request(body())
    return {'message': 'If the account exists, a reset code was sent.'}

def reset():
    data = body()
    t = table('verification_tokens_t')
    token = r.one('verification_tokens_t', t.c.token_hash == hashlib.sha256(str(data.get('token', '')).encode()).hexdigest(), t.c.purpose == 'PASSWORD_RESET', t.c.consumed_at.is_(None), t.c.expires_at > s.now())
    if not token:
        abort(400, 'Invalid or expired code')
    count = db.session.execute(update(t).where(t.c.token_id == token['token_id'], t.c.consumed_at.is_(None)).values(consumed_at=s.now())).rowcount
    if not count:
        abort(400, 'Code already used')
    r.change('users_t', token['user_id'], {'password_hash': s.password(data.get('password')), 'password_changed_at': s.now()})
    sessions = table('auth_sessions_t')
    db.session.execute(update(sessions).where(sessions.c.user_id == token['user_id']).values(revoked_at=s.now()))
    db.session.commit()
    return {'ok': True}
