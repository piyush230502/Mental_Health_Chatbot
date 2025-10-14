
import streamlit as st
import json
import datetime
import re
from typing import List, Dict, Any
import time
import requests
import hashlib

# Configure Streamlit page
st.set_page_config(
    page_title="MindWell - AI Mental Health Support",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for mental health theme
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #4A90E2 0%, #50C9C3 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }

    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 4px solid #4A90E2;
    }

    .user-message {
        background-color: #E3F2FD;
        border-left-color: #2196F3;
    }

    .assistant-message {
        background-color: #F1F8E9;
        border-left-color: #4CAF50;
    }

    .crisis-alert {
        background-color: #FFEBEE;
        border: 2px solid #F44336;
        padding: 1rem;
        border-radius: 8px;
        color: #C62828;
        font-weight: bold;
    }

    .mood-tracker {
        background-color: #F8F9FA;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #DEE2E6;
    }

    .emergency-resources {
        background-color: #FFF3E0;
        padding: 1rem;
        border-radius: 8px;
        border: 2px solid #FF9800;
    }
</style>
""", unsafe_allow_html=True)

class MentalHealthChatbot:
    def __init__(self):
        self.crisis_keywords = [
            "suicide", "kill myself", "end it all", "not worth living",
            "better off dead", "want to die", "hurt myself", "self harm"
        ]

        self.therapeutic_responses = {
            "anxiety": [
                "I hear that you're feeling anxious. That can be really difficult. Can you tell me what thoughts are going through your mind right now?",
                "Anxiety can feel overwhelming. Let's try a grounding technique - can you name 5 things you can see around you?",
                "It sounds like you're experiencing anxiety. Remember that this feeling is temporary and will pass. What usually helps you feel calmer?"
            ],
            "depression": [
                "I'm sorry you're feeling this way. Your feelings are valid. What's been making you feel most down lately?",
                "Depression can make everything feel heavy. Have you been able to do any activities that usually bring you some comfort?",
                "These feelings can be really difficult to bear. You're not alone in this. What's one small thing that brought you even a tiny bit of joy recently?"
            ],
            "stress": [
                "It sounds like you're dealing with a lot of stress right now. That can be exhausting. What's contributing most to your stress?",
                "Stress can feel overwhelming. Let's break this down - what's the most pressing thing you're worried about?",
                "I understand you're feeling stressed. Sometimes it helps to focus on what we can control. What's one thing within your control right now?"
            ]
        }

        self.cbt_techniques = {
            "thought_challenging": [
                "Let's examine this thought together. What evidence supports this belief?",
                "What evidence goes against this thought? Sometimes our minds focus only on the negative.",
                "If a good friend had this exact thought, what would you tell them?",
                "Is this thought helping you or making things harder? What might be a more balanced way to think about this?"
            ],
            "behavioral_activation": [
                "What's one small activity you could do today that might improve your mood, even slightly?",
                "When did you last do something you enjoy? Could you make time for that today?",
                "Sometimes taking action, even small steps, can help shift our mood. What's one tiny thing you could accomplish right now?"
            ]
        }

    def detect_crisis(self, message: str) -> bool:
        """Detect potential crisis situations"""
        message_lower = message.lower()
        return any(keyword in message_lower for keyword in self.crisis_keywords)

    def analyze_mood_keywords(self, message: str) -> str:
        """Analyze message for mood-related keywords"""
        message_lower = message.lower()

        anxiety_keywords = ["anxious", "worried", "panic", "stress", "nervous", "fear"]
        depression_keywords = ["sad", "depressed", "hopeless", "empty", "worthless", "down"]
        stress_keywords = ["stressed", "overwhelmed", "pressure", "busy", "exhausted"]

        if any(word in message_lower for word in anxiety_keywords):
            return "anxiety"
        elif any(word in message_lower for word in depression_keywords):
            return "depression"
        elif any(word in message_lower for word in stress_keywords):
            return "stress"
        else:
            return "general"

    def get_therapeutic_response(self, message: str, mood_type: str) -> str:
        """Generate therapeutic response based on mood analysis"""
        import random

        if mood_type in self.therapeutic_responses:
            responses = self.therapeutic_responses[mood_type]
            return random.choice(responses)
        else:
            # General supportive responses
            general_responses = [
                "Thank you for sharing that with me. How are you feeling about this situation?",
                "I'm here to listen and support you. What would be most helpful for you right now?",
                "It sounds like you're going through something difficult. Can you tell me more about what's been on your mind?",
                "I appreciate you opening up. What thoughts or feelings are you experiencing around this?"
            ]
            return random.choice(general_responses)

    def get_cbt_suggestion(self, mood_type: str) -> str:
        """Provide CBT-based suggestions"""
        import random

        if mood_type == "anxiety":
            return random.choice(self.cbt_techniques["thought_challenging"])
        elif mood_type in ["depression", "stress"]:
            return random.choice(self.cbt_techniques["behavioral_activation"])
        else:
            all_techniques = self.cbt_techniques["thought_challenging"] + self.cbt_techniques["behavioral_activation"]
            return random.choice(all_techniques)

def simulate_ollama_response(message: str, chatbot: MentalHealthChatbot) -> str:
    """Simulate Ollama LLaMA response for demonstration"""

    # Check for crisis
    if chatbot.detect_crisis(message):
        return """🚨 I'm very concerned about what you've shared. Your life has value and meaning. Please reach out for immediate help:

**Crisis Resources:**
• National Suicide Prevention Lifeline: 988
• Crisis Text Line: Text HOME to 741741
• Emergency Services: 911

You don't have to go through this alone. Professional counselors are available 24/7 to help you through this difficult time."""

    # Analyze mood and provide appropriate response
    mood_type = chatbot.analyze_mood_keywords(message)
    therapeutic_response = chatbot.get_therapeutic_response(message, mood_type)

    # Add CBT technique if appropriate
    if mood_type != "general":
        cbt_suggestion = chatbot.get_cbt_suggestion(mood_type)
        return f"{therapeutic_response}\n\n💡 **Therapeutic Insight:** {cbt_suggestion}"

    return therapeutic_response

# For production with actual Ollama integration
def get_ollama_response(message: str, chatbot: MentalHealthChatbot) -> str:
    """Get response from Ollama LLaMA model"""
    try:
        # Check for crisis first
        if chatbot.detect_crisis(message):
            return simulate_ollama_response(message, chatbot)

        # Prepare therapeutic prompt
        mood_type = chatbot.analyze_mood_keywords(message)

        system_prompt = f"""You are MindWell, a compassionate AI mental health support assistant. You provide empathetic, evidence-based responses using CBT principles. 

Key guidelines:
- Be warm, empathetic, and non-judgmental
- Use active listening and validation
- Incorporate CBT techniques like thought challenging and behavioral activation
- Encourage professional help when appropriate
- Never provide medical diagnoses
- Focus on coping strategies and emotional support
- The user seems to be experiencing: {mood_type}

User message: {message}

Respond with empathy and provide appropriate therapeutic guidance."""

        # Make request to Ollama API
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",  # or your preferred model
                "prompt": system_prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "max_tokens": 500
                }
            },
            timeout=30
        )

        if response.status_code == 200:
            return response.json().get("response", "I'm here to listen. Could you tell me more?")
        else:
            return "I'm having trouble connecting right now. How are you feeling, and what would be most helpful?"

    except Exception as e:
        # Fallback to simulated response
        return simulate_ollama_response(message, chatbot)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "mood_ratings" not in st.session_state:
    st.session_state.mood_ratings = []
if "session_start" not in st.session_state:
    st.session_state.session_start = datetime.datetime.now()
if "consent_given" not in st.session_state:
    st.session_state.consent_given = False
if "chatbot" not in st.session_state:
    st.session_state.chatbot = MentalHealthChatbot()

# Privacy Consent Screen
if not st.session_state.consent_given:
    st.markdown("""
    <div class="main-header">
        <h1>🧠 MindWell - AI Mental Health Support</h1>
        <p>Your mental health companion powered by compassionate AI</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Privacy & Consent")

    st.markdown("""
    **Important Information:**

    • This is an AI assistant designed to provide mental health support and resources
    • I am **not a replacement** for professional therapy or medical care
    • Your conversations are kept private and are not permanently stored
    • In crisis situations, I will provide emergency resources and encourage professional help
    • This service is for supportive conversations and coping strategies

    **Emergency Resources:**
    - **Crisis:** National Suicide Prevention Lifeline: **988**
    - **Text Support:** Crisis Text Line: Text **HOME to 741741**
    - **Emergency:** Call **911**
    """)

    consent = st.checkbox("I understand and consent to using this AI mental health support service")

    if st.button("Begin Session", disabled=not consent):
        st.session_state.consent_given = True
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Hello! I'm MindWell, your AI mental health support companion. I'm here to provide a safe space for you to share your thoughts and feelings. How are you doing today?"
        })
        st.rerun()

    st.stop()

# Main Chat Interface
col1, col2 = st.columns([3, 1])

with col1:
    st.markdown("""
    <div class="main-header">
        <h2>🧠 MindWell Chat</h2>
        <p>A safe space for mental health support</p>
    </div>
    """, unsafe_allow_html=True)

    # Display chat messages
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>You:</strong> {message["content"]}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-message assistant-message">
                <strong>MindWell:</strong> {message["content"]}
            </div>
            """, unsafe_allow_html=True)

with col2:
    st.markdown("### 🎯 Session Tools")

    # Mood Rating
    st.markdown("**Current Mood** (1-10):")
    mood = st.slider("Rate your mood", 1, 10, 5, key="mood_slider")

    if st.button("Log Mood"):
        st.session_state.mood_ratings.append({
            "timestamp": datetime.datetime.now(),
            "rating": mood
        })
        st.success(f"Mood logged: {mood}/10")

    # Mood History
    if st.session_state.mood_ratings:
        st.markdown("**Mood Trends:**")
        recent_moods = [r["rating"] for r in st.session_state.mood_ratings[-5:]]
        st.line_chart(recent_moods)

    # Quick Coping Strategies
    st.markdown("### 🌟 Quick Coping Tools")

    if st.button("🫁 Breathing Exercise"):
        st.markdown("""
        **4-7-8 Breathing:**
        1. Inhale for 4 counts
        2. Hold for 7 counts  
        3. Exhale for 8 counts
        4. Repeat 3-4 times
        """)

    if st.button("🧘 Grounding Technique"):
        st.markdown("""
        **5-4-3-2-1 Grounding:**
        - 5 things you can see
        - 4 things you can touch
        - 3 things you can hear
        - 2 things you can smell
        - 1 thing you can taste
        """)

    # Emergency Resources
    st.markdown("""
    <div class="emergency-resources">
        <h4>🚨 Emergency Resources</h4>
        <p><strong>Crisis:</strong> 988</p>
        <p><strong>Text:</strong> HOME to 741741</p>
        <p><strong>Emergency:</strong> 911</p>
    </div>
    """, unsafe_allow_html=True)

    # Session Summary
    if len(st.session_state.messages) > 2:
        st.markdown("### 📊 Session Summary")
        session_duration = datetime.datetime.now() - st.session_state.session_start
        st.write(f"Duration: {session_duration.seconds // 60} minutes")
        st.write(f"Messages: {len(st.session_state.messages)}")

        if st.session_state.mood_ratings:
            avg_mood = sum(r["rating"] for r in st.session_state.mood_ratings) / len(st.session_state.mood_ratings)
            st.write(f"Average mood: {avg_mood:.1f}/10")

# Place chat input at top-level (cannot use inside columns)
user_input = st.chat_input("Share your thoughts and feelings...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Generate response using Ollama (or simulation for demo)
    with st.spinner("MindWell is thinking..."):
        # For production: use get_ollama_response(user_input, st.session_state.chatbot)
        # For demo: use simulate_ollama_response
        response = simulate_ollama_response(user_input, st.session_state.chatbot)

    # Add assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})

    st.rerun()

# Footer
st.markdown("""
---
**Disclaimer:** MindWell is an AI assistant for mental health support and education. 
It is not a substitute for professional medical advice, diagnosis, or treatment. 
Always seek professional help for serious mental health concerns.
""")
