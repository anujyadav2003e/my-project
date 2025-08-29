import speech_recognition as sr
import pyttsx3
import requests
import google.generativeai as genai
import datetime
import time
import json
from config import GEMINI_API_KEY, WEATHER_API_KEY, NEWS_API_KEY

# 🔹 Initialize Gemini
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# 🔹 Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty("rate", 175)   # Speed of voice
engine.setProperty("volume", 1.0) # Volume 0.0 to 1.0

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)  # reduce background noise
        print("🎙️ Listening...")
        audio = r.listen(source, timeout=5, phrase_time_limit=8)
    try:
        text = r.recognize_google(audio)
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Network error. Please check your internet.")
        return ""

# 🔹 Weather
def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    data = requests.get(url).json()
    if data.get("main"):
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        return f"The weather in {city} is {desc} with {temp} degrees Celsius."
    return "Sorry, I couldn't fetch the weather right now."

# 🔹 News
def get_news(topic="technology"):
    url = f"https://newsapi.org/v2/everything?q={topic}&apiKey={NEWS_API_KEY}"
    articles = requests.get(url).json().get("articles", [])
    if articles:
        return f"Top news: {articles[0]['title']}"
    return "Sorry, I couldn't fetch news right now."

# 🔹 Reminders
reminders = []

def set_reminder(task, time_in_minutes):
    remind_time = datetime.datetime.now() + datetime.timedelta(minutes=time_in_minutes)
    reminders.append((task, remind_time))
    return f"Reminder set for {task} in {time_in_minutes} minutes."

def check_reminders():
    now = datetime.datetime.now()
    for task, remind_time in reminders[:]:
        if now >= remind_time:
            speak(f"Reminder: {task}")
            reminders.remove((task, remind_time))

# 🔹 Use Gemini for intent parsing
def process_with_gemini(command):
    prompt = f"""
    You are a voice assistant. 
    Parse this user command into JSON:
    {{"task": "reminder/weather/news/general/exit", "content": "...", "time": "optional"}}
    Command: {command}
    """
    response = model.generate_content(prompt)
    try:
        return json.loads(response.text.strip("```json").strip("```"))
    except:
        return {"task": "general", "content": command}

# 🔹 Main loop
def main():
    speak("Hello! I am your real-time assistant. How can I help you?")
    while True:
        command = listen()
        if not command:
            continue

        intent = process_with_gemini(command)

        if intent["task"] == "reminder":
            task = intent.get("content", "something")
            minutes = int(intent.get("time", "1").split()[0])  # default 1 minute
            speak(set_reminder(task, minutes))

        elif intent["task"] == "weather":
            city = intent.get("content", "Mumbai")
            speak(get_weather(city))

        elif intent["task"] == "news":
            topic = intent.get("content", "technology")
            speak(get_news(topic))

        elif intent["task"] == "exit":
            speak("Goodbye! Have a great day.")
            break

        else:  # General Q&A
            response = model.generate_content(command)
            speak(response.text)

        check_reminders()
        time.sleep(1)

if __name__ == "__main__":
    main()
