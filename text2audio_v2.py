import pyttsx3
from pypdf import PdfReader

# Read PDF
reader = PdfReader("legal-doc.pdf")
page = reader.pages[0]
text = page.extract_text()

# Initialize TTS
speak = pyttsx3.init()

# Callback when a word starts
def on_word(name, location, length):
    print(text[location: location + length], end=" ", flush=True)

# Connect the callback
speak.connect('started-word', on_word)

# Speak
speak.say(text)
speak.runAndWait()
