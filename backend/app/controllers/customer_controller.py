from ..routes import api
from ..services import customer_operations as logic

@api.route('/customer/<resource>', methods=['GET', 'POST', 'PATCH'])
@api.route('/customer/<resource>/<int:key>', methods=['GET', 'PATCH', 'DELETE'])
def customer(resource, key=None):
    return logic.customer(resource, key)
