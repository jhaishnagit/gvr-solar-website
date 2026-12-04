import os
from pathlib import Path
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.exceptions import HTTPException
from dotenv import load_dotenv
from .models import db, load_models

def create_app():
    load_dotenv(Path(__file__).resolve().parents[1] / '.env')
    app = Flask(__name__)
    secret = os.getenv('JWT_SECRET_KEY', '')
    if len(secret) < 32 or secret.startswith('replace-'):
        raise RuntimeError('Configure a strong JWT_SECRET_KEY')
    app.config.update(SQLALCHEMY_DATABASE_URI=os.environ['DATABASE_URL'], JWT_SECRET_KEY=secret, MAX_CONTENT_LENGTH=100 * 1024 * 1024, UPLOAD_FOLDER=str(Path(__file__).resolve().parents[1] / 'uploads'))
    db.init_app(app)
    JWTManager(app)
    CORS(app, resources={'/api/*': {'origins': os.getenv('FRONTEND_ORIGIN', 'http://localhost:5173')}})
    limiter = Limiter(get_remote_address, app=app, default_limits=['300 per minute'], storage_uri=os.getenv('RATE_LIMIT_STORAGE', 'memory://'))
    from .controllers import api, login, admin_login, register, forgot, reset, enquiry
    for view in (login, admin_login, register, forgot, reset, enquiry):
        limiter.limit('10 per minute')(view)
    app.register_blueprint(api)

    @app.errorhandler(HTTPException)
    def http_error(error):
        return ({'message': error.description}, error.code)

    @app.errorhandler(SQLAlchemyError)
    def db_error(error):
        db.session.rollback()
        app.logger.exception('Database operation failed')
        return ({'message': 'Invalid or conflicting database operation'}, 409)

    @app.after_request
    def headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        return response
    with app.app_context():
        load_models()
    return app
