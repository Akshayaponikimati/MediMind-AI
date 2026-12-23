from app.database import SessionLocal
from app.models import User

db = SessionLocal()

users = db.query(User).all()

for user in users:
    print("ID:", user.id)
    print("Name:", user.name)
    print("Email:", user.email)
    print("----------------")

db.close()