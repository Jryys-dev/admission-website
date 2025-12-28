from app import app, db
from models import User
with app.app_context():
    db.create_all()
    admin = User(username='admin', role='admin')
    admin.set_password('password')
    db.session.add(admin)
    db.session.commit()
    print("Admin added")