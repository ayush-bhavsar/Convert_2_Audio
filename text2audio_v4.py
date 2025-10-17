
import pyttsx3
from pypdf import PdfReader
import argparse
import os

def list_voices(engine):
    voices = engine.getProperty('voices')
    for idx, voice in enumerate(voices):
        print(f"{idx}: {voice.name} ({voice.languages})")
    return voices

def extract_text_from_pdf(pdf_path, page_num=0):
    reader = PdfReader(pdf_path)
    page = reader.pages[page_num]
    return page.extract_text()

def preview_audio(engine, text):
    print("\nPreviewing audio...")
    engine.say(text)
    engine.runAndWait()

def save_audio(engine, text, output_path):
    print(f"Saving audio to {output_path}...")
    engine.save_to_file(text, output_path)
    engine.runAndWait()

def main():
    parser = argparse.ArgumentParser(description="Text to AudioBook CLI")
    parser.add_argument("-i", "--input", required=True, help="Input PDF file")
    parser.add_argument("-o", "--output", help="Output audio file (WAV)")
    parser.add_argument("-v", "--voice", type=int, help="Voice index")
    parser.add_argument("-r", "--rate", type=int, help="Speech rate")
    parser.add_argument("--preview", action="store_true", help="Preview audio before saving")
    parser.add_argument("-p", "--page", type=int, default=0, help="Page number to extract (default: 0)")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Input file {args.input} not found.")
        return

    text = extract_text_from_pdf(args.input, args.page)
    if not text:
        print("No text found on the specified page.")
        return

    engine = pyttsx3.init()
    voices = engine.getProperty('voices')

    if args.voice is not None:
        if 0 <= args.voice < len(voices):
            engine.setProperty('voice', voices[args.voice].id)
        else:
            print("Invalid voice index. Using default.")
    else:
        print("Available voices:")
        list_voices(engine)

    if args.rate:
        engine.setProperty('rate', args.rate)

    if args.preview:
        preview_audio(engine, text)

    if args.output:
        save_audio(engine, text, args.output)
        print("Audio saved.")
    elif not args.preview:
        print("No output file specified. Use --preview to listen or --output to save.")

if __name__ == "__main__":
    main()
