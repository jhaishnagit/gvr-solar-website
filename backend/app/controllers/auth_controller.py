from ..routes import api
from ..services import auth_operations as logic

@api.post('/auth/register')
def register():
    return logic.register()

@api.post('/auth/login')
def login():
    return logic.login()

@api.post('/auth/admin/login')
def admin_login():
    return logic.admin_login()

@api.post('/auth/logout')
def logout():
    return logic.logout()

@api.post('/auth/forgot')
def forgot():
    return logic.forgot()

@api.post('/auth/reset')
def reset():
    return logic.reset()
