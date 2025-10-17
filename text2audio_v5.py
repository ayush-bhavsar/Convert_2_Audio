

import pyttsx3
from pypdf import PdfReader
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os

def extract_text_from_pdf(pdf_path, page_num=0):
    try:
        reader = PdfReader(pdf_path)
        page = reader.pages[page_num]
        return page.extract_text()
    except Exception as e:
        return None

def preview_audio(engine, text):
    engine.say(text)
    engine.runAndWait()

def save_audio(engine, text, output_path):
    engine.save_to_file(text, output_path)
    engine.runAndWait()

class AudioBookGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Text to AudioBook GUI")

        self.engine = pyttsx3.init()
        self.voices = self.engine.getProperty('voices')

        self.pdf_path = tk.StringVar()
        self.page_num = tk.IntVar(value=0)
        self.voice_idx = tk.IntVar(value=0)
        self.rate = tk.IntVar(value=self.engine.getProperty('rate'))
        self.output_path = tk.StringVar()

        self.text = None

        self.create_widgets()

    def create_widgets(self):
        frm = tk.Frame(self.root)
        frm.pack(padx=10, pady=10)

        tk.Label(frm, text="PDF File:").grid(row=0, column=0, sticky="e")
        tk.Entry(frm, textvariable=self.pdf_path, width=40).grid(row=0, column=1)
        tk.Button(frm, text="Browse", command=self.browse_pdf).grid(row=0, column=2)

        tk.Label(frm, text="Page Number:").grid(row=1, column=0, sticky="e")
        tk.Entry(frm, textvariable=self.page_num, width=5).grid(row=1, column=1, sticky="w")

        tk.Label(frm, text="Voice:").grid(row=2, column=0, sticky="e")
        self.voice_combo = ttk.Combobox(frm, values=[f"{i}: {v.name}" for i, v in enumerate(self.voices)], width=30)
        self.voice_combo.current(0)
        self.voice_combo.grid(row=2, column=1, columnspan=2, sticky="w")

        tk.Label(frm, text="Speech Rate:").grid(row=3, column=0, sticky="e")
        tk.Entry(frm, textvariable=self.rate, width=7).grid(row=3, column=1, sticky="w")

        tk.Label(frm, text="Output File:").grid(row=4, column=0, sticky="e")
        tk.Entry(frm, textvariable=self.output_path, width=40).grid(row=4, column=1)
        tk.Button(frm, text="Browse", command=self.browse_output).grid(row=4, column=2)

        tk.Button(frm, text="Preview", command=self.preview).grid(row=5, column=0, pady=10)
        tk.Button(frm, text="Save Audio", command=self.save_audio_file).grid(row=5, column=1, pady=10)

    def browse_pdf(self):
        file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if file_path:
            self.pdf_path.set(file_path)

    def browse_output(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".wav", filetypes=[("WAV Files", "*.wav")])
        if file_path:
            self.output_path.set(file_path)

    def get_text(self):
        pdf = self.pdf_path.get()
        page = self.page_num.get()
        if not os.path.exists(pdf):
            messagebox.showerror("Error", "PDF file not found.")
            return None
        text = extract_text_from_pdf(pdf, page)
        if not text:
            messagebox.showerror("Error", "No text found on the specified page.")
            return None
        return text

    def set_voice_and_rate(self):
        idx = self.voice_combo.current()
        self.engine.setProperty('voice', self.voices[idx].id)
        self.engine.setProperty('rate', self.rate.get())

    def preview(self):
        text = self.get_text()
        if text:
            self.set_voice_and_rate()
            preview_audio(self.engine, text)

    def save_audio_file(self):
        text = self.get_text()
        out_path = self.output_path.get()
        if text and out_path:
            self.set_voice_and_rate()
            save_audio(self.engine, text, out_path)
            messagebox.showinfo("Success", f"Audio saved to {out_path}")
        elif not out_path:
            messagebox.showerror("Error", "Please specify an output file.")

if __name__ == "__main__":
    root = tk.Tk()
    app = AudioBookGUI(root)
    root.mainloop()