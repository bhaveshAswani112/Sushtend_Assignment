import os
import csv
from fastapi import FastAPI, Request
from groq import Groq
from pydantic import BaseModel,Field
from typing import Literal
import json
from dotenv import load_dotenv

load_dotenv()


class ResponseType(BaseModel) :
    summary: str = Field(description="A concise summary of the call transcript", example="The customer called to inquire about their recent order and expressed satisfaction with the service.")
    sentiment: str = Literal["positive", "negative", "neutral"]


model_schema = ResponseType.model_json_schema()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()

@app.post("/analyze_transcript")
async def analyze_transcript(request: Request):
    data = await request.json()
    transcript = data.get("transcript")

    if not transcript:
        return {"error": "Transcript not provided"}
    
    response_format = {
        "type": "json_schema",
        "json_schema": {
            "name": "ResponseType",       
            "schema": model_schema
        }
    }

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system",
            "content": (
                "You are an expert in analyzing customer call transcripts. "
                "Provide a concise summary (2-3 sentences) and "
                "the customer's sentiment (positive/neutral/negative)."
            )},
            {"role": "user",
            "content": f"Transcript: \"{transcript}\"\n\nPlease provide a summary and sentiment."},
        ],
        model="openai/gpt-oss-20b",
        response_format=response_format
    )

    analysis = chat_completion.choices[0].message.content
    analysis = json.loads(analysis)
    summary = analysis.get("summary", "")
    sentiment = analysis.get("sentiment", "")

    file_exists = os.path.isfile("call_analysis.csv")
    with open("call_analysis.csv", "a", newline="") as csvfile:
        writer = csv.writer(csvfile)
        if not file_exists:
            writer.writerow(["Transcript", "Summary", "Sentiment"]) 
        writer.writerow([transcript, summary, sentiment])


    return {
        "transcript": transcript,
        "summary": summary,
        "sentiment": sentiment,
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)