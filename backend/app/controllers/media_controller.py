from ..routes import api
from ..services import media_operations as logic

@api.post('/admin/upload')
def upload():
    return logic.upload()

@api.get('/media/<int:key>')
def media(key):
    return logic.media(key)
