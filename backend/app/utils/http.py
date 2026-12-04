from flask import request, abort

def body():
    data = request.get_json()
    if not isinstance(data, dict):
        abort(400, 'Expected JSON object')
    return data

def paging():
    return dict(limit=min(100, max(1, request.args.get('limit', 50, type=int))), offset=max(0, request.args.get('offset', 0, type=int)))
