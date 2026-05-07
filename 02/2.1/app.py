from fastapi import FastAPI
from models import Feedback

app = FastAPI()

feedbacks = []

@app.post("/feedback")
async def user_feedback(feedback:Feedback):
    feedbacks.append(feedback.model_dump())
    return {"message": f"Feedback received. Thank you, {feedback.name}"}

