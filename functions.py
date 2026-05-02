import pyttsx3
import speech_recognition as sr
import datetime
import pyjokes
import os

# ---------- TTS ----------
engine = pyttsx3.init()
engine.setProperty("rate", 130)

def speechtx(text):
    engine.say(text)
    engine.runAndWait()

# ---------- Speech to Text ----------
recognizer = sr.Recognizer()

def sptext():
    try:
        print(" Listening...")
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.3)
            audio = recognizer.listen(source)  # BLOCKS until user speaks
        print(" Processing...")
        return recognizer.recognize_google(audio, language="en-IN")
    except:
        print(" Could not understand")
        return None

# ---------- Notes ----------
NOTE_FILE = "assistant_notes.txt"

def write_note(text=None):
    if not text:
        speechtx("What should I write?")
        text = sptext()
    if text:
        with open(NOTE_FILE, "a") as f:
            f.write(text + "\n")
        speechtx("Note saved!")

def read_note():
    if os.path.exists(NOTE_FILE):
        with open(NOTE_FILE, "r") as f:
            content = f.read()
        if content.strip() == "":
            speechtx("Your note is empty")
        else:
            speechtx(content)
    else:
        speechtx("No notes found.")

# ---------- Time ----------
def tell_time():
    now = datetime.datetime.now()
    speechtx(f"The time is {now.hour}:{now.minute}")

# ---------- Joke ----------
def tell_joke():
    joke = pyjokes.get_joke(language='en', category='all')
    speechtx(joke)
