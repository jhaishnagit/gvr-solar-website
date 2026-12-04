import re
from datetime import datetime, timezone
from flask import abort
from werkzeug.security import generate_password_hash

def now():
    return datetime.now(timezone.utc)

def mobile(value):
    value = re.sub('[\\s-]', '', str(value or ''))
    if re.fullmatch('[6-9]\\d{9}', value):
        value = '+91' + value
    if not re.fullmatch('\\+[1-9]\\d{7,14}', value):
        abort(400, 'Invalid mobile number')
    return value

def email(value):
    value = str(value or '').strip().lower()
    if not re.fullmatch('[^\\s@]+@[^\\s@]+\\.[^\\s@]+', value):
        abort(400, 'Invalid email')
    return value

def password(value):
    if not isinstance(value, str) or not 10 <= len(value) <= 128:
        abort(400, 'Password must contain 10–128 characters')
    return generate_password_hash(value)
