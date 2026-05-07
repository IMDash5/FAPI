from fastapi import FastAPI
from models import User

app = FastAPI()

user = User(
    name = "Ваше Имя и Фамилия",
    id = 1
)

@app.get("/users")
async def user_info():
    return user