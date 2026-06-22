from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import text
from database import engine

app = FastAPI()

class UserCreate(BaseModel):
    name: str
    email: str

class UserUpdate(BaseModel):
    name: str
    email: str

@app.get("/users")
def get_all_users():
    with engine.connect() as conn:
        result = conn.execute(
            text("select * from users")
        )

        users = []
        for row in result:
            users.append(
                {
                    "id": row.id,
                    "name" : row.name,
                    "email": row.email
                }
            )
        return users
    
@app.post("/users")
def create_user(user: UserCreate):
    with engine.connect() as conn:
        conn.execute(
            text(
                """
                INSERT INTO users (name, email)
                VALUES (:name, :email)
                """
            ),
            {
                "name": user.name,
                "email": user.email
            }
        )
        conn.commit()

    return {"message": "user created"}

@app.get("/users/{id}")
def get_user_by_id(id: int):
    with engine.connect() as conn:
        user=conn.execute(
            text(
                """
                select * from users
                where id = :id
                """
            ),
            {
                "id": id
            }
        ).first()
        
        if user is None:
            return {"message": "User not found"}

        return {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }

@app.delete("/users/{id}")
def delete_user(id: int):
    with engine.connect() as conn:
        result = conn.execute(
            text(
                """
                Delete from users
                where id = :id
                """
            ),
            {
                "id": id
            }
        )

        if result.rowcount == 0:
            return {"success": False, "message": "user not found."}
        conn.commit()

        return {
            "success": True,
            "message": "user deleted"
        }
    
@app.put("/users/{id}")
def update_user(id: int, user: UserUpdate):
    with engine.connect() as conn:
        result = conn.execute(
            text(
                """
                update users
                set
                    name = :name,
                    email = :email
                where id = :id
                """
            ),
            {
                "id" : id,
                "name": user.name,
                "email": user.email
            }
        )
        if result.rowcount == 0:
            return {
                "success": False,
                "message": "user not found"
            }
        conn.commit()

        return {
            "success": True,
            "message": "user updated"
        }