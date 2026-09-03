#x = [1,2,3]
#print(dir (x))
#print(x.__add__)

#import datetime

#x = datetime.datetime.now()

#print(x) 

import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

# Initialize Text-to-Speech Engine
engine = pyttsx3.init()

# Set voice properties (Optional: change voice speed/gender)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # 0 for male, 1 for female voice
engine.setProperty('rate', 170)             # Speed of speech

def speak(text):
    """Converts text to speech."""
    print(f"JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()

def wish_user():
    """Greets the user based on time of day."""
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning, sir!")
    elif 12 <= hour < 18:
        speak("Good Afternoon, sir!")
    else:
        speak("Good Evening, sir!")
    speak("I am JARVIS. How may I assist you today?")

def listen():
    """Listens to microphone input and converts it to text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.pause_threshold = 1
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"User: {query}")
        return query.lower()
    except sr.UnknownValueError:
        speak("I didn't quite catch that. Could you repeat?")
        return "none"
    except sr.RequestError:
        speak("Network error. Please check your internet connection.")
        return "none"

def run_jarvis():
    wish_user()
    
    while True:
        query = listen()

        if query == "none":
            continue

        # Basic Commands & Automations
        if 'time' in query:
            str_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {str_time}")

        elif 'open youtube' in query:
            speak("Opening YouTube.")
            webbrowser.open("https://youtube.com")

        elif 'open google' in query:
            speak("Opening Google.")
            webbrowser.open("https://https://s.amizone.net/Home")

        elif 'open notepad' in query:
            speak("Opening Notepad.")
            # Adjust path according to your OS
            os.system("notepad.exe" if os.name == 'nt' else "open -a TextEdit")

        elif 'exit' in query or 'stop' in query or 'bye' in query:
            speak("Shutting down systems. Goodbye, sir!")
            break

if __name__ == "__main__":
    run_jarvis()