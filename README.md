# Sentiment Intelligence & NLP Analytical Framework

<div align="left">
  <img src="https://img.shields.io/badge/Domain-Natural%20Language%20Processing-8B5CF6?style=for-the-badge&logo=python" alt="Domain" />
  <img src="https://img.shields.io/badge/Engine-VADER%20NLP-10B981?style=for-the-badge&logo=huggingface&logoColor=white" alt="Engine" />
  <img src="https://img.shields.io/badge/Insight-Deep%20Extraction-EF4444?style=for-the-badge" alt="Metric" />
</div>

<br>

An enterprise-grade NLP intelligence system designed to analyze intern feedback and reviews at **Internee.pk**. This framework integrates advanced sentiment classification with multi-keyword heuristics to extract structural strengths and operational weaknesses, providing HR with a real-time pulse of intern satisfaction and mentorship efficacy.

---

## 🏗️ System Architecture & Execution Pipeline

```mermaid
graph TD
    A["Raw Feedback Ingestion"] --> B["Lexicon-Based Sentiment Scoring"]
    A --> C["Keyword Heuristic Extraction"]
    B --> D["Compound Polarity Analysis"]
    C --> E["Domain-Specific Insight Mapping"]
    D --> F["Sentiment Categorization (POS/NEG/NEU)"]
    E --> G["Operational Insight Clustering"]
    F --> H["FastAPI Inference Layer"]
    G --> H
    H --> I["Glow-Themed NLP Dashboard"]
    I --> J["Management Decision Matrix"]
```

---

## 🔬 Methodology & Feature Engineering

### **Sentiment Scoring: Compound Polarity**
The pipeline utilizes a high-performance lexicon-based approach (VADER) optimized for social and professional feedback context. The compound score ($\mathcal{C}$) is calculated as a normalized sum of valence scores ($\alpha$):
$$\mathcal{C} = \frac{\sum \alpha}{\sqrt{(\sum \alpha)^2 + \beta}}$$
where $\beta$ is a normalization constant (defaulting to 15). 

This approach ensures stable classification even in low-resource environments while maintaining high precision for short-form feedback.

---

## 📂 Deliverables Layout

```text
Sentiment-Feedback-Analyzer/
│
├── backend.py              # FastAPI Server with VADER NLP Integration
├── main.py                 # Standalone NLP Testing Module
├── requirements.txt        # Production dependency manifest
│
└── static/                 # Glow-Themed UI Assets
    ├── index.html          # Analysis Interface
    ├── style.css           # Modern Vibrant Styling
    └── script.js           # Real-Time NLP Processing Logic
```

---

## 📊 Insight Taxonomy

The system dynamically extracts the following structural markers from intern reviews:

| Category | Indicators (Keywords) | Operational Impact |
| :--- | :--- | :--- |
| **Mentorship** | `mentor, guidance, supervisor` | Measures training quality |
| **Workload** | `pressure, busy, tasks, workload` | Identifies burn-out risk |
| **Learning** | `learned, growth, technical` | Measures skill acquisition |
| **Culture** | `environment, team, culture` | Measures company alignment |

---

## 💻 Local Execution Guide

### **1. Provision Runtime Environment**
Ensure the optimized NLP libraries are provisioned:
```bash
pip install vaderSentiment fastapi uvicorn
```

### **2. Launch NLP Intelligence Engine**
Execute the unified backend to serve the sentiment API:
```bash
python backend.py
```

### **3. Access Sentiment Dashboard**
Initialize the analytics interface to analyze feedback in real-time:
`http://localhost:8001`

---
*Developed for Internee.pk AI Intelligence Suite.*
