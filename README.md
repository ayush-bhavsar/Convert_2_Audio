# Text to AudioBook Converter

A Python-based text-to-speech application that converts PDF documents into audio files. This project includes multiple versions with progressively enhanced features, from basic PDF-to-speech functionality to a full-featured GUI application.

## Project Overview

This repository contains five versions of a text-to-speech converter, each building upon the previous version with additional functionality:

- **text2audio.py**: Basic PDF to speech conversion
- **text2audio_v2.py**: Added real-time word highlighting
- **text2audio_v3.py**: Interactive voice and rate selection
- **text2audio_v4.py**: Command-line interface with audio saving
- **text2audio_v5.py**: Graphical user interface

## Features

### Version 1 (text2audio.py)
- Basic PDF text extraction
- Text-to-speech conversion using pyttsx3
- Reads first page of PDF document

### Version 2 (text2audio_v2.py)
- All features from Version 1
- Real-time word highlighting during speech
- Console output shows currently spoken word

### Version 3 (text2audio_v3.py)
- All features from Version 2
- Interactive voice selection from available system voices
- Customizable speech rate
- User input for voice and rate preferences

### Version 4 (text2audio_v4.py)
- Command-line interface (CLI)
- Audio preview functionality
- Save audio to WAV file
- Configurable page selection
- Voice and rate selection via arguments
- Modular code structure with separate functions

### Version 5 (text2audio_v5.py)
- Graphical User Interface (GUI) using Tkinter
- File browser for PDF selection
- Dropdown menu for voice selection
- Speech rate adjustment
- Audio preview before saving
- Save audio to WAV file with file browser
- Error handling with user-friendly messages

## Requirements

### Dependencies

```
pyttsx3
pypdf
tkinter (included with Python)
```

### Installation

Install required packages using pip:

```bash
pip install pyttsx3 pypdf
```

Note: `tkinter` is typically included with Python installations. If not available, install it via your system package manager.

## Usage

### Version 1-3 (Basic Scripts)

Edit the PDF filename in the script and run:

```bash
python text2audio.py
```

For Version 3, follow the interactive prompts to select voice and speech rate.

### Version 4 (CLI)

The CLI version supports multiple command-line arguments:

#### Basic Usage

Preview audio:
```bash
python text2audio_v4.py -i input.pdf --preview
```

Save audio to file:
```bash
python text2audio_v4.py -i input.pdf -o output.wav
```

#### Advanced Options

Specify voice, rate, and page:
```bash
python text2audio_v4.py -i input.pdf -o output.wav -v 1 -r 150 -p 0
```

#### CLI Arguments

- `-i, --input`: Input PDF file (required)
- `-o, --output`: Output audio file path (WAV format)
- `-v, --voice`: Voice index (integer)
- `-r, --rate`: Speech rate (integer, e.g., 150)
- `--preview`: Preview audio before saving
- `-p, --page`: Page number to extract (default: 0)

#### Help

View all available options:
```bash
python text2audio_v4.py -h
```

### Version 5 (GUI)

Launch the graphical interface:

```bash
python text2audio_v5.py
```

#### GUI Features

1. **PDF Selection**: Click "Browse" to select your PDF file
2. **Page Number**: Enter the page number to convert (0-indexed)
3. **Voice Selection**: Choose from available system voices via dropdown
4. **Speech Rate**: Adjust the speed of speech
5. **Output File**: Click "Browse" to set the output WAV file location
6. **Preview**: Listen to the audio before saving
7. **Save Audio**: Generate and save the audio file

## How It Works

### PDF Text Extraction

The application uses `pypdf` (formerly PyPDF2) to read PDF files and extract text content from specified pages.

### Text-to-Speech Engine

The `pyttsx3` library provides cross-platform text-to-speech functionality:

- Works offline without internet connection
- Supports multiple voices (system-dependent)
- Customizable speech rate and volume
- Can save audio to WAV files

### Voice Selection

The application enumerates available system voices and allows selection by index. Available voices depend on your operating system:

- **Windows**: Microsoft SAPI5 voices
- **macOS**: NSSpeechSynthesizer voices
- **Linux**: eSpeak voices

### Audio Output

- Version 1-3: Real-time speech output only
- Version 4-5: Can preview audio and save to WAV format

## File Structure

```
audioBook/
├── text2audio.py          # Version 1: Basic functionality
├── text2audio_v2.py       # Version 2: Word highlighting
├── text2audio_v3.py       # Version 3: Interactive selection
├── text2audio_v4.py       # Version 4: CLI with saving
├── text2audio_v5.py       # Version 5: GUI application
├── ayush.pdf              # Sample PDF file
├── cn.pdf                 # Sample PDF file
├── JD.pdf                 # Sample PDF file
└── README.md              # This file
```

## Error Handling

### Version 4-5 Features

- File existence validation
- Page number range checking
- Voice index validation
- Speech rate validation
- Empty text detection
- User-friendly error messages

## Customization

### Adjusting Speech Rate

Speech rate typically ranges from 100 to 300 words per minute:
- **Slow**: 100-150 WPM
- **Normal**: 150-200 WPM
- **Fast**: 200-300 WPM

### Adding Custom Voices

Install additional TTS voices on your system to expand voice options:

- **Windows**: Install SAPI5 voices
- **macOS**: Download voices from System Preferences
- **Linux**: Install additional eSpeak voices

## Limitations

- Only extracts text from PDFs (no OCR for images)
- Single page conversion at a time
- Audio output limited to WAV format
- Voice quality depends on system TTS engine
- Text formatting may not be preserved

## Future Enhancements

Potential improvements for future versions:

- Multi-page PDF conversion
- Batch processing multiple files
- Support for other document formats (DOCX, TXT, EPUB)
- MP3 output format support
- Text preprocessing and cleaning
- Chapter/section detection
- Bookmark support
- Progress bar for long conversions
- Pause/resume functionality
- Audio quality settings

## Troubleshooting

### Common Issues

**Issue**: No voices available
- **Solution**: Ensure your system has TTS voices installed

**Issue**: PDF text extraction fails
- **Solution**: Verify PDF is not encrypted or image-based

**Issue**: Audio file not saving
- **Solution**: Check write permissions for output directory

**Issue**: tkinter not found (Version 5)
- **Solution**: Install tkinter via system package manager

## License

This project is available for educational and personal use.

## Contributing

Contributions are welcome. Please ensure code follows the existing structure and includes appropriate error handling.

## Author

Created as a text-to-speech PDF converter with progressive feature enhancements.

## Acknowledgments

- pyttsx3 library for cross-platform TTS functionality
- pypdf library for PDF text extraction
- Python's tkinter for GUI development
