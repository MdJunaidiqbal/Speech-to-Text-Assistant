# Speech-to-Text Assistant using Python

A Python-based Speech-to-Text Converter and Assistant that can convert your voice into text, respond to commands, and talk back to you.

## Features
- Converts speech to text in real-time
- Supports multiple languages:
  - English (`en-US`)
  - Hindi (`hi-IN`)
  - Kannada (`kn-IN`)
- Responds to voice commands:
  - "What is this project?"
  - "What is AI?"
  - Open Calculator, Spotify, Google, YouTube
  - Search Wikipedia
  - Say Goodbye
- Save recognized text to a file
- Interactive GUI with live clock and buttons for listening, speaking, saving, and clearing text

## Requirements
- Python 3.11+
- Libraries:
  - `speechrecognition`
  - `pyttsx3`
  - `gtts`
  - `pygame`
  - `tkinter` (usually comes pre-installed with Python)
  - `requests`  

## Installation
Note: This project requires Python 3.11 or higher.

Clone the repository:
git clone https://github.com/MdJunaidiqbal/Speech-to-Text-Assistant.git

Navigate to the project folder:
cd Speech-to-Text-Assistant

(Optional but recommended) Create a virtual environment:
python -m venv venv

Activate the virtual environment:
Windows (PowerShell):
.\venv\Scripts\Activate.ps1

Windows (CMD):
.\venv\Scripts\activate

Linux / macOS:
source venv/bin/activate

## Install the required dependencies:
pip install -r requirements.txt
Optional: If you don’t have a requirements.txt yet, you can install directly:
pip install speechrecognition pyttsx3 pygame gtts

## Usage
Run the main program:
python main.py
Select your language from the dropdown.
Click the 🎤 button to start speech-to-text.
Click the 🔊 button to hear the recognized text.
Use the 💾 button to save text, and 🗑 button to clear the text.
Use the “Commands” button to activate assistant commands like opening apps or searching online.
Supported Commands
"What is this project?"
"What is AI?"
"Open calculator"
"Open Spotify"
"Open Google"
"Open YouTube"
"Search <term> in Wikipedia"
"Bye" to exit

## License
This project is open-source and free to use.
