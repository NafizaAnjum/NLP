#pip install pyttsx3
import pyttsx3
import os

text = "I am a student of Computer Science and Engineering."

engine = pyttsx3.init()

folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "speech.wav")

# Save audio as WAV
engine.save_to_file(text, file_path)
engine.runAndWait()

print("Input Text:", text)
print("Audio generated successfully.")

# Play the audio
os.startfile(file_path)