# ----- Simple Virtual Assistant -----
# Features:
# - Voice input (SpeechRecognition)
# - Text-to-speech (pyttsx3)
# - Wikipedia info
# - Open websites
# - Tell time

import datetime
import time
import speech_recognition as sr
import pyttsx3
import wikipedia
import webbrowser

# Initialize text-to-speech engine
engine = pyttsx3.init('sapi5')  # 'sapi5' driver for Windows
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # male = 0, female = 1 (if available)
engine.setProperty('rate', 270)
# text = "Hello, I am your virtual assistant. How can I help you today?"
# print(text)
# engine.say(text)
# engine.runAndWait()

def speak(text):
    """Speak and print text."""
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()
    time.sleep(1)

def wish_me():
    """Greet user based on time."""
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("How can I help you today?")


def take_command():
    """Take voice command from user, fallback to text input."""
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print("You said:", query)
            return query.lower()
    except Exception:
        print("Microphone not working or unclear voice.")
        return input("Type your command: ").lower()

def main():
    wish_me()
    while True:
        query = take_command()

        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            topic = query.replace("wikipedia", "").strip()
            try:
                result = wikipedia.summary(topic, sentences=2)
                speak(result)
            except:
                speak("Sorry, I couldn’t find information on that.")

        elif 'open youtube' in query:
            speak("Opening YouTube...")
            webbrowser.open("https://www.youtube.com")

        elif 'open google' in query:
            speak("Opening Google...")
            webbrowser.open("https://www.google.com")

        elif 'time' in query:
            time_now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time_now}")

        elif 'stop' in query or 'exit' in query or 'quit' in query:
            speak("Goodbye! Have a nice day.")
            break

        else:
            speak("I didn’t understand that. Please try again.")

if __name__ == "__main__":
    main()
