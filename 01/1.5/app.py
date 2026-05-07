from fastapi import FastAPI
from models import User

app = FastAPI()

@app.post("/user")
async def user_create(user: User):

    is_adult = user.age >= 18
    responce = user.model_dump()
    responce["is_adult"] = is_adult

    return responce