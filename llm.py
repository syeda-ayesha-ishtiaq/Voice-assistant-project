"""
llm.py
Handles sending user text to the Groq LLM API and returning the response text.
Groq uses an OpenAI-compatible API format.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()  # reads .env into environment variables

import streamlit as st

# Try Streamlit Cloud's secrets manager first (used when deployed),
# fall back to .env / local environment variable (used when running locally)
try:
    API_KEY = st.secrets["GROQ_API_KEY"]
except (FileNotFoundError, KeyError):
    API_KEY = os.getenv("GROQ_API_KEY")
API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama-3.1-8b-instant"  # fast, free-tier friendly model

# Keeps conversation history so the assistant remembers earlier turns
conversation_history = [
    {
        "role": "system",
        "content": (
            "You are a helpful, friendly voice assistant. "
            "Keep your responses concise (2-3 sentences) since they will be spoken aloud."
        )
    }
]


def get_llm_response(user_text):
    """
    Sends user text to the Groq API and returns the assistant's reply.
    """
    if not API_KEY:
        return "Error: No API key found. Please set GROQ_API_KEY in your .env file."

    # Basic text cleaning before sending (Objective #4 in your spec)
    cleaned_text = user_text.strip()

    conversation_history.append({"role": "user", "content": cleaned_text})

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": MODEL,
        "messages": conversation_history,
        "max_tokens": 300,
        "temperature": 1.5,
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=15)
        response.raise_for_status()
        data = response.json()

        ai_text = data["choices"][0]["message"]["content"]

        conversation_history.append({"role": "assistant", "content": ai_text})
        return ai_text

    except requests.exceptions.RequestException as e:
        return f"Sorry, I had trouble reaching the assistant service: {e}"

    except (KeyError, IndexError):
        return "Sorry, I received an unexpected response format from the API."