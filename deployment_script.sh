#!/bin/bash
# deployment_script.sh - Production deployment script

echo "🚀 Deploying MindWell Mental Health Chatbot..."

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "❌ Ollama not found. Please install Ollama first."
    echo "Visit: https://ollama.ai"
    exit 1
fi

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+."
    exit 1
fi

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

# Pull LLaMA model if not exists
echo "🤖 Checking LLaMA model..."
if ! ollama list | grep -q "llama3.2"; then
    echo "⬇️ Downloading LLaMA 3.2 model..."
    ollama pull llama3.2
fi

# Start Ollama server in background if not running
if ! pgrep -f "ollama serve" > /dev/null; then
    echo "🔧 Starting Ollama server..."
    ollama serve &
    sleep 5
fi

# Start the Streamlit application
echo "🌟 Starting MindWell application..."
echo "🔗 Access the application at: http://localhost:8501"
streamlit run mental_health_chatbot.py --server.port=8501 --server.address=0.0.0.0
