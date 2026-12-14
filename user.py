from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

USERS = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
]


class UserCreate(BaseModel):
    name: str
    email: str


class User:
    def create_user(self, name: str, email: str):
        user = {"id": len(USERS) + 1, "name": name, "email": email}
        USERS.append(user)
        return user


@app.get("/users")
def get_users():
    return USERS


@app.post("/users")
def create_user(payload: UserCreate):
    return User().create_user(payload.name, payload.email)