# MindWell - AI Mental Health Support Chatbot

A compassionate AI-powered mental health support chatbot built with Streamlit and LLaMA (via Ollama).

---

## 🚀 Live Demo

**Try the app right now:**  
👉 [Live Application]((https://www.perplexity.ai/apps/bf305c5e-71ce-46db-9550-044fbad03925))

---

## Features

- 🧠 **Empathetic AI Conversations**: CBT-based therapeutic responses
- 🎯 **Crisis Detection**: Automatic detection of self-harm/suicide indicators
- 📊 **Mood Tracking**: Track mood patterns over time
- 🌟 **Coping Tools**: Breathing exercises, grounding techniques
- 🔒 **Privacy First**: No permanent data storage, consent-based
- 🚨 **Emergency Resources**: Quick access to crisis hotlines
- 📱 **Mobile Responsive**: Works on all devices

## Installation & Setup

### Prerequisites
- Python 3.9
- [Ollama](https://ollama.ai/) installed and running

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Install and Setup Ollama
```bash
# Install Ollama (visit https://ollama.ai for your OS)
# Pull LLaMA model
ollama pull llama3.2

# Start Ollama server (if not already running)
ollama serve
```

### Step 3: Run the Application
```bash
streamlit run mental_health_chatbot.py
```

### Step 4: Access the Application
Open your browser and navigate to `http://localhost:8501`

## System Architecture

### Frontend (Streamlit)
- Clean, responsive UI with mental health-focused design
- Real-time chat interface
- Mood tracking and visualization
- Emergency resource integration

### Backend (Python)
- CBT-based response generation
- Crisis detection algorithms
- Session state management
- Privacy and security measures

### AI Engine (LLaMA via Ollama)
- Local model inference for privacy
- Therapeutic prompt engineering
- Context-aware conversations
- Fallback response systems

## Safety Features

### Crisis Detection
- Keyword-based detection of self-harm/suicide indicators
- Immediate escalation to emergency resources
- Clear disclaimers about AI limitations

### Privacy & Security
- No permanent conversation storage
- Local AI processing via Ollama
- Consent-based interactions
- HTTPS-ready for deployment

### Ethical Guidelines
- Clear AI identity disclosure
- Professional therapy recommendations
- Emergency resource prominence
- Non-diagnostic approach

## Deployment

### Local Development
```bash
streamlit run mental_health_chatbot.py
```

### Production Deployment

#### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY mental_health_chatbot.py .
EXPOSE 8501

CMD ["streamlit", "run", "mental_health_chatbot.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

#### Environment Variables
```bash
export OLLAMA_HOST=localhost:11434
export STREAMLIT_SERVER_PORT=8501
```

## Usage Examples

### Basic Conversation
```
User: "I'm feeling really anxious about my exams"
MindWell: "I hear that you're feeling anxious about your exams. That can be really stressful. Can you tell me what specific thoughts are going through your mind about the exams?"
```

### Crisis Detection
```
User: "I don't want to live anymore"
MindWell: "🚨 I'm very concerned about what you've shared. Your life has value and meaning. Please reach out for immediate help:
• National Suicide Prevention Lifeline: 988
• Crisis Text Line: Text HOME to 741741"
```

## Configuration

### Model Selection
Modify the `get_ollama_response()` function to use different models:
```python
"model": "llama3.2",  # or "llama2", "codellama", etc.
```

### Response Customization
Update the `MentalHealthChatbot` class to customize:
- Crisis keywords
- Therapeutic responses
- CBT techniques
- Coping strategies

## Compliance & Ethics

### Data Privacy
- GDPR compliant (no personal data retention)
- HIPAA considerations (not a medical device)
- User consent requirements

### Professional Standards
- Clear AI limitations disclosure
- Professional therapy recommendations
- Crisis intervention protocols
- Regular content review

## Contributing

1. Fork the repository
2. Create a feature branch
3. Implement changes with tests
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Disclaimer

MindWell is an AI assistant for mental health support and education. It is not a substitute for professional medical advice, diagnosis, or treatment. Always seek professional help for serious mental health concerns.

## Support

For technical issues or questions:
- Create an issue on GitHub
- Review the documentation
- Check Ollama status and logs
