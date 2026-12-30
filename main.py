import os
import time
from dotenv import load_dotenv
from fastapi import FastAPI
from google import genai
from google.genai import types
from pydantic import BaseModel
import database

# Load environment variables
load_dotenv()

# Initialize Gemini client
api_key = os.getenv("GEMINI_API_KEY")
client= genai.Client(api_key=api_key,http_options=types.HttpOptions(timeout=30_000))

fastapi = FastAPI()#Get FastAPI obj
database.create_table() #Createe table in DB

class Review(BaseModel):
    text: str

class Sentiment(BaseModel):
    label: str
    rating: int

class SavedSentiment(Sentiment):
    id: int
    text: str

@fastapi.get("/test")
def index():
    return {"message":"Hello World"}

@fastapi.post("/feedback")
def feedback(review:Review):
    start = time.perf_counter()
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Here i am attaching review give the rating between 1(very Bad) to 10(Very Good) and label must be positive,negative or neutral"
                 f"Review:{review.text}",
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Sentiment
        )
    )
    print(f"Done gemini response in {time.perf_counter() - start:.2f}")
    parsed_response = response.parsed
    result = [
        {
            "label": parsed_response.label,
            "text": review.text,
            "score": parsed_response.rating
        }
    ]
    database.save_review(result)
    return parsed_response

@fastapi.get("/feedback", response_model=list[SavedSentiment])
def get_sentiment() -> list[SavedSentiment]:
    rows = database.load_review()
    return [
        SavedSentiment(
            id=row["id"],
            label=row["label"],
            text=row["text"],
            rating=row["score"],
        )
        for row in rows
    ]
