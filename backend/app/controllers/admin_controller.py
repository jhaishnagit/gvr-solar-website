from ..routes import api
from ..services import admin_operations as logic

@api.route('/admin/<resource>', methods=['GET', 'POST'])
@api.route('/admin/<resource>/<int:key>', methods=['GET', 'PATCH', 'DELETE'])
def admin(resource, key=None):
    return logic.admin(resource, key)
