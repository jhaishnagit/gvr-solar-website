from flask import abort
from ..models import table
from .. import repositories as repo
from ..config.resources import RESOURCES

def clean(resource, data):
    name, fields = RESOURCES[resource]
    result = {k: v for k, v in data.items() if k in fields.split()}
    for k, v in list(result.items()):
        if k.endswith('_url') and v and (not str(v).startswith(('https://', 'http://', '/'))):
            abort(400, 'Invalid URL')
    if resource == "services" and "features" in result:
        features = result["features"]
        if not isinstance(features, list) or any(not isinstance(x, str) for x in features):
            abort(400, "Features must be a list of text values")
        result["features"] = [x.strip() for x in features if x.strip()]
    return result

def active(name):
    t = table(name)
    return [t.c.deleted_at.is_(None)] if 'deleted_at' in t.c else []

def audit(user, resource, action, key):
    repo.create('audit_logs_t', dict(actor_user_id=user['user_id'], module_name=resource, action_type=action, entity_type=resource, entity_id=key))
