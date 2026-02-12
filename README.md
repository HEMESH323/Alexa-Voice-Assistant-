🗣️ Alexa Voice Assistant using Python

A simple Python-based voice assistant that can recognize speech commands and perform tasks like playing YouTube songs, telling time, searching Wikipedia, and telling jokes using Text-to-Speech.

✨ Features

✅ Voice Command Recognition
✅ Text-to-Speech Response
✅ Play Songs on YouTube
✅ Tell Current Time
✅ Wikipedia Search
✅ Joke Generator
✅ Continuous Listening Mode
✅ Wake Word Detection ("Alexa")


🛠️ Tech Stack

Python 3.x

SpeechRecognition

pyttsx3 (Offline TTS)

PyWhatKit

Wikipedia API

PyJokes

📦 Libraries Used
Library	Purpose
speech_recognition	Convert voice to text
pyttsx3	Text to speech
pywhatkit	Play YouTube videos
wikipedia	Fetch information
pyjokes	Generate jokes
datetime	Time handling

⚙️ Installation
🔹 Step 1 — Clone Repository
git clone https://github.com/yourusername/alexa-python-assistant.git
cd alexa-python-assistant

🔹 Step 2 — Install Python Dependencies
pip install speechrecognition pyttsx3 pywhatkit wikipedia pyjokes pyaudio

🔹 Step 3 — Install System Dependencies (Linux Only)
sudo apt update
sudo apt install espeak libespeak1 libespeak-dev -y
sudo apt install portaudio19-dev python3-pyaudio -y
sudo apt install pulseaudio alsa-utils -y

▶️ How To Run
python main.py

🎤 Example Voice Commands

Try saying:

Alexa play Shape of You
Alexa what is time
Alexa who is Virat Kohli
Alexa tell me a joke
Alexa stop