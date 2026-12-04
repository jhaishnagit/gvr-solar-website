import uuid, hashlib, secrets, os, smtplib
from datetime import timedelta
from email.message import EmailMessage
from flask import abort
from werkzeug.security import check_password_hash
from flask_jwt_extended import create_access_token, get_jwt_identity, verify_jwt_in_request
from ..models import db, table
from .. import repositories as repo
from .validation import now, mobile, email, password

def role(code):
    return repo.one('roles_t', table('roles_t').c.role_code == code)['role_id']

def register(data, code='CUSTOMER'):
    name = str(data.get('full_name', '')).strip()
    if not name or len(name) > 150:
        abort(400, 'Enter a valid name')
    user = repo.create('users_t', dict(full_name=name, email=email(data.get('email')), mobile_number=mobile(data.get('mobile_number')), password_hash=password(data.get('password')), role_id=role(code)))
    if code == 'CUSTOMER':
        repo.create('customer_profiles_t', dict(user_id=user['user_id'], customer_code=uuid.uuid4().hex, customer_name=name, contact_email=user['email'], contact_mobile=user['mobile_number']))
    db.session.commit()
    return user['user_id']

def login(data, code):
    identity = str(data.get('identity', '')).strip().lower()
    t = table('users_t')
    user = repo.one('users_t', t.c.email == identity if '@' in identity else t.c.mobile_number == mobile(identity), t.c.role_id == role(code), t.c.deleted_at.is_(None))
    if not user or user['account_status'] != 'ACTIVE' or (not check_password_hash(user['password_hash'], str(data.get('password', '')))):
        abort(401, 'Invalid credentials')
    secret = secrets.token_urlsafe(32)
    session = repo.create('auth_sessions_t', dict(user_id=user['user_id'], refresh_token_hash=hashlib.sha256(secret.encode()).hexdigest(), expires_at=now() + timedelta(hours=8)))
    repo.change('users_t', user['user_id'], {'last_login_at': now()})
    db.session.commit()
    return {'token': create_access_token(identity=str(user['user_id']), additional_claims={'sid': session['session_id']}, expires_delta=timedelta(hours=8)), 'role': code, 'name': user['full_name']}

def actor(required=None, optional=False):
    from flask_jwt_extended import get_jwt
    verify_jwt_in_request(optional=optional)
    uid = get_jwt_identity()
    if uid is None and optional:
        return None
    t = table('users_t')
    s = table('auth_sessions_t')
    user = repo.one('users_t', t.c.user_id == int(uid), t.c.account_status == 'ACTIVE', t.c.deleted_at.is_(None))
    session = repo.one('auth_sessions_t', s.c.session_id == get_jwt().get('sid'), s.c.user_id == int(uid), s.c.revoked_at.is_(None), s.c.expires_at > now())
    if not user or not session:
        abort(401, 'Session expired')
    if required and user['role_id'] != role(required):
        abort(403)
    return user

def reset_request(data):
    if not os.getenv('SMTP_HOST'):
        abort(503, 'Password recovery email is not configured')
    t = table('users_t')
    user = repo.one('users_t', t.c.email == email(data.get('email')), t.c.deleted_at.is_(None))
    if not user:
        return
    token = secrets.token_urlsafe(32)
    repo.create('verification_tokens_t', dict(user_id=user['user_id'], destination=user['email'], token_hash=hashlib.sha256(token.encode()).hexdigest(), purpose='PASSWORD_RESET', expires_at=now() + timedelta(minutes=20)))
    msg = EmailMessage()
    msg['From'] = os.environ['SMTP_FROM']
    msg['To'] = user['email']
    msg['Subject'] = 'GVR Solar password recovery'
    msg.set_content('Your reset code: ' + token)
    with smtplib.SMTP(os.environ['SMTP_HOST'], int(os.getenv('SMTP_PORT', '587')), timeout=15) as smtp:
        smtp.starttls()
        if os.getenv('SMTP_USER'):
            smtp.login(os.environ['SMTP_USER'], os.environ['SMTP_PASSWORD'])
        smtp.send_message(msg)
    db.session.commit()
