import os
from groq import Groq
import speech_recognition as sr
import pyttsx3
from dotenv import load_dotenv

# 1. Groq API Configuration
load_dotenv()
GROQ_API = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API)

# 2. Voice (Text-to-Speech) Setup
engine = pyttsx3.init()
engine.setProperty('rate', 180) 

def speak(text):
    clean_text = text.replace('*', '').replace('#', '')
    print(f"AI: {clean_text}")
    engine.say(clean_text)
    engine.runAndWait()

# 3. Microphone (Speech-to-Text) Setup
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
        try:
            query = r.recognize_google(audio, language='en-in')
            print(f"You: {query}")
            return query
        except Exception:
            return ""

# 4. Chat History
history = [
    {"role": "system", "content": "You are a professional HR Interviewer. Keep your questions short and professional. Ask one question at a time."}
]

print("--- AI Interviewer System  ---")

start_msg = "Hello! I am your AI Interviewer. Please tell me your name and the position you are applying for."
speak(start_msg)
history.append({"role": "assistant", "content": start_msg})

# 5. Continuous Interview Loop
while True:
    user_input = listen()
    
    if user_input.lower() in ["exit", "quit", "stop"]:
        speak("Thank you for your time today. Good!")
        break

    if user_input:
        history.append({"role": "user", "content": user_input})
        try:
            # MODEL NAME HAS CHANGED: llama-3.3-70b-versatile
            chat_completion = client.chat.completions.create(
                messages=history,
                model="llama-3.3-70b-versatile", 
            )
            
            ai_reply = chat_completion.choices[0].message.content
            speak(ai_reply)
            history.append({"role": "assistant", "content": ai_reply})
            
        except Exception as e:
            print(f"Error: {e}")
            break