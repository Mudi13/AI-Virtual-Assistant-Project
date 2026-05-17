from http import client
from time import sleep
from openai import OpenAI
import speech_recognition as sr
import pyttsx3
import webbrowser
import musicLibrary
import requests
import os
from dotenv import load_dotenv
load_dotenv()

newsapi = os.getenv("NEWS_API_KEY")

def speak(text):
    engine = pyttsx3.init()   # reinit each time to avoid audio lock
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    

def aiProcess(command):
    client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )

    response = client.responses.create(
        model="gpt-5.5",
        input=[
            {
                "role": "system",
                "content": "You are Jarvis, a virtual AI assistant."
            },
            {
                "role": "user",
                "content": command
            }
        ]
    )

    return response.output_text


def get_news():
    speak("Fetching the latest news.")
    r_news = requests.get(
        f"https://newsapi.org/v2/top-headlines?country=us&pageSize=3&apiKey={newsapi}"
    )
    if r_news.status_code == 200:
        data = r_news.json()
        articles = data.get("articles", [])
        if not articles:
            speak("I could not find any news right now.")
            return
        for article in articles:
            title = article.get("title")
            if title:
                speak(title)
    else:
        speak("I could not fetch news right now.")
    

def processCommand(c):
    if "google" in c.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
        
    elif "youtube" in c.lower():
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
        
    elif "linkedin" in c.lower():
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")
        
    elif "facebook" in c.lower():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
        
    elif "twitter" in c.lower():
        speak("Opening Twitter")
        webbrowser.open("https://www.twitter.com")
        
    elif "github" in c.lower():
        speak("Opening GitHub")
        webbrowser.open("https://www.github.com")
        
    elif c.lower().startswith("play"):
        song  = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
        
    elif "news" in c.lower():
        get_news()
    
    else:
        # Let OpenAi handle the Request   
        output = aiProcess(c)
        speak(output)
        pass    
        
if __name__ == "__main__":
    speak("Initializing Jarvis")
    
    r = sr.Recognizer()  # create once, outside loop
    
    while True:
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout = 2, phrase_time_limit = 5)

            word = r.recognize_google(audio)
            print("Recognized:", word)

            if "jarvis" in word.lower():
                speak("Yeah, I am listening.")
                print("Jarvis Active - Speak your command")
                
                with sr.Microphone() as source:
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source, timeout=5, phrase_time_limit=5)

                command = r.recognize_google(audio)
                print("Command:", command)
                processCommand(command)

     
        except Exception as e:
            print("Error, {0}".format(e))