from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
import os

app = FastAPI(title="AI Quiz Generator")

# Put your Gemini API Key in Render Environment Variables
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

class QuizRequest(BaseModel):
    topic: str
    number: int

@app.get("/")
def home():
    return {"message": "Quiz Generator API Running"}

@app.post("/generate")
def generate_quiz(request: QuizRequest):

    prompt = f"""
Generate {request.number} multiple-choice questions on {request.topic}.

Return only this format:

Q1. Question
A) Option
B) Option
C) Option
D) Option

Answer: Correct Option

Repeat for all questions.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "quiz": response.text
    }