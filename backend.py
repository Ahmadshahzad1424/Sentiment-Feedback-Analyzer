import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import os
import logging

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("SentimentAnalyzer")

app = FastAPI(title="Internee.pk Sentiment Intelligence API")

# Mount static files
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Optimized AI Core
class SentimentEngine:
    def __init__(self):
        self.analyzer = SentimentIntensityAnalyzer()
        logger.info("Optimized NLP Engine (VADER) Ready.")

    def analyze(self, text: str):
        scores = self.analyzer.polarity_scores(text)
        compound = scores['compound']
        
        # Determine Sentiment
        if compound >= 0.05:
            sentiment = "POSITIVE"
            confidence = compound * 100
        elif compound <= -0.05:
            sentiment = "NEGATIVE"
            confidence = abs(compound) * 100
        else:
            sentiment = "NEUTRAL"
            confidence = 100 - (abs(compound) * 100)
        
        # Deep Insight Extraction
        text_lower = text.lower()
        keywords = {
            "Mentorship": ["mentor", "guidance", "help", "support", "supervisor"],
            "Workload": ["busy", "overwhelmed", "workload", "pressure", "tasks"],
            "Stipend": ["pay", "money", "stipend", "salary"],
            "Communication": ["slack", "meeting", "clarity", "communication", "response"],
            "Learning": ["learned", "skills", "knowledge", "growth", "technical", "workshop"],
            "Culture": ["culture", "environment", "team", "friendly", "people", "atmosphere"]
        }
        
        insights = []
        for area, terms in keywords.items():
            if any(term in text_lower for term in terms):
                insights.append(area)

        if not insights:
            insights = ["General Satisfaction"] if sentiment == "POSITIVE" else ["General Feedback"]
        
        return {
            "sentiment": sentiment,
            "confidence": round(confidence, 2),
            "insights": insights
        }

engine = SentimentEngine()

class FeedbackData(BaseModel):
    text: str

@app.get("/")
async def read_index():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")

@app.post("/analyze")
async def analyze_feedback(data: FeedbackData):
    try:
        if not data.text.strip():
            raise HTTPException(status_code=400, detail="Feedback text cannot be empty.")
        
        result = engine.analyze(data.text)
        return result
    except Exception as e:
        logger.error(f"Analysis Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
