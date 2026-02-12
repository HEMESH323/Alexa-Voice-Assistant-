import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia  # Corrected import
import pyautogui as pg
import mouseinfo
import pyjokes
import sys

listener = sr.Recognizer()
engine = pyttsx3.init()

voices = engine.getProperty('voices')

if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)
else:
    engine.setProperty('voice', voices[0].id)

def engine_talk(text):
    print(f"Alexa is saying : {text}")
    engine.say(text)
    engine.runAndWait()

def user_commands():
    try:
        with sr.Microphone() as source:
            listener.adjust_for_ambient_noise(source)
            print("start speaking !!")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'alexa' in command:
                command = command.replace('alexa', '')
                print(f"user said : {command}")
# Corrected print statement
                return command
    except Exception as e:
        print(f"Error : {e}")
        return ""

def run_alexa():
    command = user_commands()
    if command:
        if 'play' in command:
            song = command.replace('play', '')
            engine_talk('playing' + song)
            pywhatkit.playonyt(song)
        elif 'time' in command:
            time = datetime.datetime.now().strftime('%I:%M %p')
            engine_talk('current time is' + time)
        elif 'who is' in command:
            name = command.replace('who is', '')
            try:
                info = wikipedia.summary(name, 1)
                print(info)
                engine_talk(info)
            except (wikipedia.exceptions.DisambiguationError, wikipedia.exceptions.PageError) as e:
                engine_talk(f"I am sorry, I could not find information about {name}. {e}")
        elif 'joke' in command:
            engine_talk(pyjokes.get_joke())
        elif 'stop' in command:
            sys.exit()
        else:
            print("I could not hear you properly")
    else:
        print("I could not hear you properly")

while True:
    run_alexa()  