import pyttsx3
from pypdf import PdfReader

# Read PDF
reader = PdfReader("legal-doc.pdf")
page = reader.pages[0]
text = page.extract_text()

# Initialize TTS
speak = pyttsx3.init()

# List available voices
voices = speak.getProperty('voices')
print("Available voices:")
for idx, voice in enumerate(voices):
    print(f"{idx}: {voice.name} ({voice.languages})")

# Select voice
voice_idx = input(f"Select voice [0-{len(voices)-1}]: ")
try:
    voice_idx = int(voice_idx)
    speak.setProperty('voice', voices[voice_idx].id)
except (ValueError, IndexError):
    print("Invalid selection. Using default voice.")

# Set speech rate
rate = speak.getProperty('rate')
print(f"Current speech rate: {rate}")
rate_input = input("Enter desired speech rate (e.g., 150): ")
try:
    speak.setProperty('rate', int(rate_input))
except ValueError:
    print("Invalid rate. Using default.")

# Callback when a word starts
def on_word(name, location, length):
    print(text[location: location + length], end=" ", flush=True)

# Connect the callback
speak.connect('started-word', on_word)

# Speak
speak.say(text)
speak.runAndWait()