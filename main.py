from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel
app = FastAPI()
class User(SQLModel):
    id: int = None
    username: str
    password: str
db_users = [
    User(id=1, username="john", password="secret"),
    User(id=2, username="pepe", password="123"),
    User(id=3, username="ana", password="abc")
]
def encontrar_usuario(username: str):
    for user in db_users:
        if user.username == username:
            return user
    return None
@app.post("/users")
def create_user(user: User):
    for u in db_users:
        if u.username == user.username:
            raise HTTPException(status_code=400, detail="Usuario ya existe")
    user.id = len(db_users) + 1
    db_users.append(user)
    return user
@app.get("/users")
def get_users():
    return db_users
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for user in db_users:
        if user.id == user_id:
            db_users.remove(user)
            return {"message": "Usuario eliminado"}
    raise HTTPException(status_code=404, detail="Usuario no encontrado")
@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in db_users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")
@app.post("/login")
def login(user: User):
    db_user = encontrar_usuario(user.username)
    if db_user is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    if db_user.password != user.password:
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")
    return {"message": f"Bienvenido {user.username}"}