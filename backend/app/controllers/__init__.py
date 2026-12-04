from ..routes import api
from . import auth_controller
from . import public_controller
from . import admin_controller
from . import customer_controller
from . import media_controller
from .auth_controller import login, admin_login, register, forgot, reset
from .public_controller import enquiry
