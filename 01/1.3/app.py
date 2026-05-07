from fastapi import FastAPI

app = FastAPI()

@app.post("/calculate")
async def root(num1, num2):
    return {"result": int(num1) + int(num2)}