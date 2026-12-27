# NGO AI Chatbot

An AI chatbot that answers common questions about our NGO.

## Features
- Finds the closest answers from the FAQ (sentence embeddings)
- Gemini API writes the reply in the user's language
- Falls back to the FAQ answer if Gemini is unavailable
- Keeps the chat history on screen

## Tech
Python, Flask, sentence-transformers, Gemini API, HTML, CSS, JavaScript

## How to run
1. pip install flask sentence-transformers google-genai
2. Set the GEMINI_API_KEY environment variable
3. python app.py
4. Open http://127.0.0.1:5000
