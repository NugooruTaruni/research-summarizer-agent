# Research Summarizer Agent

An AI-powered research text summarizer and classifier built with **Google Agent Development Kit (ADK)** and **Gemini 2.5 Flash**, deployed on **Google Cloud Run**.

## What It Does

1. **Text Summarization**: Takes any text input and returns a structured summary with key findings, methodology, conclusions, and significance.

2. **Text Classification**: Analyzes input text and categorizes it into domains like Science, Technology, Healthcare, Business, etc.

## Live Demo

Deployed on Cloud Run: `https://adk-default-service-name-1096663387067.us-central1.run.app`

## Tech Stack

- **Google ADK** - Agent Development Kit framework
- **Gemini 2.5 Flash** - LLM for inference
- **Google Cloud Run** - Serverless deployment
- **Python 3.12**

## Project Structure
```
research_summarizer_agent/
├── requirements.txt
├── README.md
└── summarizer_agent/
    ├── __init__.py
    ├── agent.py
    └── .env
```

## How to Run Locally
```bash
pip install google-adk
adk web summarizer_agent
```

## Deployment
```bash
adk deploy cloud_run \
  --project=YOUR_PROJECT_ID \
  --region=us-central1 \
  --with_ui \
  summarizer_agent
```

## Usage Examples

- **Summarize**: "Summarize this: Large language models have shown remarkable abilities in natural language understanding and generation tasks."
- **Classify**: "Classify this text: The CRISPR-Cas9 gene editing technology has shown promising results in treating sickle cell disease."

## Built For

Google Cloud Gen AI Academy APAC Edition - Cohort 1, Track 1: Build and Deploy AI Agents

## Author

Taruni Nugooru
MS Data Science, New York University
