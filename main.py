from fastapi import FastAPI
from pydantic import BaseModel
from database import SessionLocal
from models import User

app = FastAPI()

class UserCreate(BaseModel):
    name: str
    email: str

class UserUpdate(BaseModel):
    name: str
    email: str
@app.get("/users")
def get_all_users():

    session = SessionLocal()

    users = session.query(User).all()

    return [
        {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
        for user in users
    ]


@app.get("/users/{id}")
def get_user_by_id(id: int):

    session = SessionLocal()

    user = session.get(User, id)

    if user is None:
        return {"message": "User not found"}

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email
    }


@app.post("/users")
def create_user(user: UserCreate):

    session = SessionLocal()

    new_user = User(
        name=user.name,
        email=user.email
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return {
        "success": True,
        "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
        }
    }


@app.put("/users/{id}")
def update_user(id: int, user: UserUpdate):

    session = SessionLocal()

    existing_user = session.get(User, id)

    if existing_user is None:
        return {
            "success": False,
            "message": "user not found"
        }

    existing_user.name = user.name
    existing_user.email = user.email

    session.commit()
    session.refresh(existing_user)

    return {
        "success": True,
        "user": {
            "id": existing_user.id,
            "name": existing_user.name,
            "email": existing_user.email
        }
    }


@app.delete("/users/{id}")
def delete_user(id: int):

    session = SessionLocal()

    user = session.get(User, id)

    if user is None:
        return {
            "success": False,
            "message": "user not found"
        }

    session.delete(user)
    session.commit()

    return {
        "success": True,
        "message": "user deleted"
    }