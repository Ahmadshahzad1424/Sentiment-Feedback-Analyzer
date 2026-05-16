import pandas as pd
import numpy as np
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import torch
from typing import List, Dict
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class FeedbackSentimentAnalyzer:
    """
    State-of-the-art Sentiment Analysis for Internship Feedback.
    Uses DistilBERT fine-tuned on SST-2 for high accuracy sentiment classification.
    """
    
    def __init__(self, model_name: str = "distilbert-base-uncased-finetuned-sst-2-english"):
        logger.info(f"Initializing Sentiment Analyzer with {model_name}...")
        self.device = 0 if torch.cuda.is_available() else -1
        self.classifier = pipeline("sentiment-analysis", model=model_name, device=self.device)
        
    def analyze_batch(self, feedbacks: List[str]) -> pd.DataFrame:
        """
        Analyzes a list of feedback strings and returns a structured DataFrame.
        """
        logger.info(f"Analyzing {len(feedbacks)} feedback entries...")
        results = self.classifier(feedbacks)
        
        # Format results
        data = []
        for text, res in zip(feedbacks, results):
            data.append({
                'feedback_text': text,
                'sentiment': res['label'],
                'confidence_score': res['score']
            })
            
        df = pd.DataFrame(data)
        
        # Calculate overall satisfaction index
        pos_count = len(df[df['sentiment'] == 'POSITIVE'])
        satisfaction_index = (pos_count / len(df)) * 100
        logger.info(f"Batch Analysis Complete. Satisfaction Index: {satisfaction_index:.2f}%")
        
        return df

    def get_improvement_areas(self, feedback_df: pd.DataFrame) -> List[str]:
        """
        Heuristic-based extraction of improvement areas from negative feedback.
        In a production system, this could be done with Zero-Shot classification.
        """
        negative_feedback = feedback_df[feedback_df['sentiment'] == 'NEGATIVE']['feedback_text'].tolist()
        
        # Simple keyword-based extraction for this module
        keywords = {
            'mentorship': ['mentor', 'guidance', 'help', 'support'],
            'workload': ['busy', 'overwhelmed', 'workload', 'tasks', 'pressure'],
            'stipend': ['pay', 'stipend', 'salary', 'money'],
            'technical': ['tools', 'tech', 'software', 'documentation'],
            'communication': ['clarity', 'meeting', 'slack', 'communication']
        }
        
        areas = []
        for feedback in negative_feedback:
            feedback_lower = feedback.lower()
            for area, terms in keywords.items():
                if any(term in feedback_lower for term in terms):
                    areas.append(area)
        
        return list(set(areas))

if __name__ == "__main__":
    # Sample Feedback Data
    sample_feedbacks = [
        "The internship was amazing! I learned so much about AI and the mentors were very helpful.",
        "The tasks were a bit overwhelming and I didn't get enough guidance from my supervisor.",
        "Great experience overall, but the documentation for the project was very confusing.",
        "I love the company culture, but I wish there were more technical workshops.",
        "Terrible experience. No one responded to my queries for three days.",
        "Internee.pk provided a great platform for my first professional step."
    ]
    
    analyzer = FeedbackSentimentAnalyzer()
    results_df = analyzer.analyze_batch(sample_feedbacks)
    
    print("\n--- Feedback Sentiment Analysis Results ---")
    print(results_df)
    
    improvement_areas = analyzer.get_improvement_areas(results_df)
    print("\n--- Identified Areas for Improvement ---")
    if improvement_areas:
        for area in improvement_areas:
            print(f"- {area.capitalize()}")
    else:
        print("No specific improvement areas identified.")
