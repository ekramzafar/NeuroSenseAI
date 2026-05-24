# 🧠 NeuroSense AI

AI that listens beyond words.

NeuroSense AI is a human-centered stress insight assistant powered by Gemma. It analyzes conversational inputs to identify emotional patterns, estimate stress indicators, and generate supportive recommendations.

## Features

- 💬 Emotional analysis
- 📊 Stress trend dashboard
- 🔒 Privacy-first design
- 🧠 Context-aware understanding
- 📈 Session insights

## Why I Built This

Traditional chat systems often generate generic responses and struggle to understand emotional context.

NeuroSense AI attempts to go beyond text and understand the emotional signals hidden in conversations.

Example:

Input:

"I have exams tomorrow and feel overwhelmed"

Output:

- Stress Level: High
- Emotion: Anxiety / Overwhelmed
- Explanation
- Personalized recommendations

## System Architecture

User Input
↓
NeuroSense Interface
↓
Gemma Processing
↓
Emotion Analysis
↓
Stress Insights
↓
Dashboard Visualization

## Tech Stack

- Python
- Streamlit
- Gemma
- OpenRouter API
- SQLite
- Plotly

## Live Demo

Hugging Face:
https://huggingface.co/spaces/ekram7/NeuroSenseAI

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
