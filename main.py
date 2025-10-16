from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import hashlib
from models import User

app = FastAPI()

users = []

def hash_pw(password):
    return hashlib.sha256(password.encode()).hexdigest()

@app.post("/users")
def add_user(user: User):
    try:
        user.password = hash_pw(user.password)
        users.append(user.dict())
        return {"message": "User added"}
    except:
        raise HTTPException(status_code=500, detail="Error adding user")


@app.get("/users")
def get_users():
    try:
        return users
    except:
        raise HTTPException(status_code=500, detail="Error fetching users")


@app.get("/users/{id}")
def get_user(id: int):
    try:
        for user in users:
            if user["id"] == id:
                return user
        raise HTTPException(status_code=404, detail="User not found")
    except HTTPException:
        raise
    except:
        raise HTTPException(status_code=500, detail="Error fetching user")


@app.put("/users/{id}")
def update_user(id: int, user: User):
    try:
        for i in range(len(users)):
            if users[i]["id"] == id:
                user.password = hash_pw(user.password)
                users[i] = user.dict()
                return {"message": "User updated"}
        raise HTTPException(status_code=404, detail="User not found")
    except HTTPException:
        raise
    except:
        raise HTTPException(status_code=500, detail="Error updating user")

@app.get("/users/{name}")
def search_users(name: str = None, email: str = None):
    try:
        results = []
        for user in users:
            if name and name.lower() in user["name"].lower():
                results.append(user)
            elif email and email.lower() in user["email"].lower():
                results.append(user)
        return results
    except:
        raise HTTPException(status_code=500, detail="Error searching users")


@app.delete("/users/{id}")
def delete_user(id: int):
    try:
        for i in range(len(users)):
            if users[i]["id"] == id:
                del users[i]
                return {"message": "User deleted"}
        raise HTTPException(status_code=404, detail="User not found")
    except HTTPException:
        raise
    except:
        raise HTTPException(status_code=500, detail="Error deleting user")