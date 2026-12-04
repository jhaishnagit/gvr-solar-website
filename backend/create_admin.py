from getpass import getpass
from app import create_app
from app.services import register
app=create_app()
with app.app_context():
    print('Admin ID:',register(dict(full_name=input('Name: '),email=input('Email: '),mobile_number=input('Mobile: '),password=getpass('Password: ')),'ADMIN'))
