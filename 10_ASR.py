import speech_recognition as sr
import os

folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "speech.wav")

r = sr.Recognizer()

# Read audio file
with sr.AudioFile(file_path) as source:
    audio = r.record(source)

# Convert audio to text
text = r.recognize_google(audio)

print("Recognized Text:", text)