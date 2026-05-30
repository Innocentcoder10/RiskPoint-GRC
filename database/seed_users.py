import bcrypt

from database.db import SessionLocal
from database.models import User

db = SessionLocal()

# ---------------------------------
# USER CREATION FUNCTION
# ---------------------------------

def create_user(username, password, role):

    existing_user = db.query(User).filter(
        User.username == username
    ).first()

    if existing_user:

        print(f"{username} already exists")

        return

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()

    new_user = User(
        username=username,
        password=hashed_password,
        role=role
    )

    db.add(new_user)

    db.commit()

    print(f"{username} created successfully")

# ---------------------------------
# CREATE USERS
# ---------------------------------

create_user("admin", "admin123", "Admin")

create_user("auditor", "audit123", "Auditor")

create_user("riskmanager", "risk123", "Risk Manager")

create_user("dpo", "dpo123", "DPO")

create_user(
    "compliance",
    "compliance123",
    "Compliance Officer"
)