from ..routes import api
from ..services import public_operations as logic

@api.get('/public/<resource>')
@api.get('/public/<resource>/<int:key>')
def public(resource, key=None):
    return logic.public(resource, key)

@api.post('/public/enquiries')
def enquiry():
    return logic.enquiry()
