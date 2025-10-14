#!/bin/bash
# Start Ollama server
ollama serve &

# Wait for Ollama to be ready
sleep 10

# Pull model if not exists
ollama pull llama3.2

# Start Streamlit app
streamlit run mental_health_chatbot.py --server.port=8501 --server.address=0.0.0.0
