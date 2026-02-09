import speech_recognition as sr
import pyttsx3
import tkinter as tk
from tkinter import messagebox
import threading
import os
import re
from gtts import gTTS
import pygame
import time
import webbrowser

# Global variable to store recognized text
recognized_text = ""

# Initialize TTS engine once
engine = pyttsx3.init()
engine.setProperty("rate", 150)

# Function to update real-time clock
def update_time():
    current_time = time.strftime("%I:%M %p").lstrip("0")
    clock_label.config(text=current_time)
    root.after(1000, update_time)

# Speak text
def speak_text(text, exit_after=False):
    def run():
        if text:
            lang = language_var.get()
            try:
                if lang == "en-US":
                    engine.say(text)
                    engine.runAndWait()

                else:
                    tts = gTTS(text=text, lang=lang.split("-")[0])
                    audio_file = "temp_audio.mp3"
                    tts.save(audio_file)
                    pygame.mixer.init()
                    pygame.mixer.music.load(audio_file)
                    pygame.mixer.music.play()
                    while pygame.mixer.music.get_busy():
                        continue
                    pygame.mixer.quit()
                    os.remove(audio_file)

                if exit_after:
                    root.quit()
            except Exception as e:
                print("Error in speech:", e)

    threading.Thread(target=run, daemon=True).start()

# Format text
def format_text(text):
    text = re.sub(r' i ', ' I ', text)
    text = text.capitalize()
    if not text.endswith(('.', '!', '?')):
        text += '.'
    return text

# Save recognized text
def save_text():
    if recognized_text:
        try:
            with open("output.txt", "a", encoding="utf-8") as f:
                f.write(recognized_text + "\n")
            messagebox.showinfo("Success", "Text saved to output.txt")
        except Exception as e:
            print("Error saving file:", e)
    else:
        messagebox.showerror("Error", "No text to save!")

# Clear text
def clear_text():
    global recognized_text
    recognized_text = ""
    label.config(text="Speech To Text", font=("Consolas", 40, "bold"), bg="#000", fg="cyan")

# Main speech recognition logic
def recognize_speech(mode="text"):
    global recognized_text
    label.config(text="Listening... 🎤", fg="red")
    root.update()

    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        try:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=12)
            raw_text = recognizer.recognize_google(audio, language=language_var.get()).lower().strip()
            formatted_text = format_text(raw_text)
            recognized_text = formatted_text
            print("You said:", formatted_text)

            if mode == "command":
                if "what is this project" in raw_text:
                    answer = "This is a Speech-to-Text Converter and Assistant, developed by using Python and AI. It can convert your voice into text, respond to commands, and even talk back to you."
                    speak_text(answer)
                    label.config(text=answer, font=("Consolas", 22), bg="#000", fg="cyan", wraplength=550, justify="center")
                    return

                elif "what is ai" in raw_text:
                    answer = "Artificial Intelligence(AI) is the simulation of human intelligence in machines. AI is used in this Project for speech recognition and text processing to convert spoken words into commands and actions."
                    speak_text(answer)
                    label.config(text=answer, font=("Consolas", 22), bg="#000", fg="cyan", wraplength=550, justify="center")
                    return

                elif "calculator" in raw_text:
                    speak_text("Opening calculator.")
                    os.system("calc" if os.name == "nt" else "gnome-calculator")

                elif "spotify" in raw_text:
                    speak_text("Opening Spotify.")
                    os.system("start Spotify" if os.name == "nt" else "Spotify")

                elif "google" in raw_text:
                    speak_text("Opening Google.")
                    webbrowser.open("https://www.google.com")

                elif "youtube" in raw_text:
                    speak_text("Opening YouTube.")
                    webbrowser.open("https://www.youtube.com")

                elif "search" in raw_text and "wikipedia" in raw_text:
                    match = re.search(r"search (.+?) in wikipedia", raw_text)
                    if match:
                        search_term = match.group(1)
                        speak_text(f"Searching {search_term} in Wikipedia.")
                        webbrowser.open(f"https://en.wikipedia.org/wiki/{search_term.replace(' ', '_')}")
                        return
                    else:
                        speak_text("Sorry, I couldn't understand the search term.")
                        return

                elif "bye" in raw_text:
                    speak_text("Goodbye! Have a nice day.", exit_after=True)
                    return

                else:
                    speak_text("Command not recognized.")
                    label.config(text="No command recognized.", font=("Consolas", 22), fg="cyan", bg="#000", wraplength=550, justify="center")
                    return

            # Show output only in speech-to-text mode
            if mode == "text":
                label.config(
                    text=formatted_text,
                    font=("Consolas", 40, "bold"),
                    bg="#000",
                    fg="cyan",
                    wraplength=550,
                    justify="center"
                )
                speak_text("You said: " + formatted_text)

        except sr.UnknownValueError:
            error_message = "Could not understand, try again!"
            label.config(text=error_message, fg="red", wraplength=550, justify="center")
            speak_text(error_message)

        except sr.RequestError:
            error_message = "Internet error, check connection!"
            label.config(text=error_message, fg="red", wraplength=550, justify="center")
            speak_text(error_message)

        except Exception as e:
            print("Speech recognition error:", e)
            error_message = "Error occurred, try again!"
            label.config(text=error_message, fg="red", wraplength=550, justify="center")
            speak_text(error_message)

# For speech-to-text button
def start_recognition():
    threading.Thread(target=recognize_speech, args=("text",), daemon=True).start()

# For commands button
def show_commands():
    threading.Thread(target=recognize_speech, args=("command",), daemon=True).start()

# Hover effect
def on_enter(event):
    event.widget.config(bg=event.widget.orig_color, relief=tk.SUNKEN)
    event.widget.config(highlightbackground=event.widget.orig_color, highlightthickness=10)

def on_leave(event):
    event.widget.config(bg=event.widget.orig_color, relief=tk.RAISED)
    event.widget.config(highlightthickness=0)

# GUI setup
root = tk.Tk()
root.title("Speech-to-Text Converter")
root.geometry("600x400")
root.configure(bg="#000")

# Clock
clock_label = tk.Label(root, font=("Times New Roman", 30, "bold"), bg="#000", fg="yellow")
clock_label.place(relx=0.9, rely=0.05, anchor="center")

# Commands button
button_commands = tk.Button(root, text="Commands", font=("Arial", 12, "bold"), bg="orange", fg="black", command=show_commands)
button_commands.place(relx=0.9, rely=0.2, anchor="center")

# Start clock
update_time() 

# Main label
label = tk.Label(root, text="Speech To Text", font=("Consolas", 40, "bold"), bg="#000", fg="cyan")
label.pack(pady=120)

# Language dropdown
language_var = tk.StringVar(root)
language_var.set("Languages")
language_options = ["en-US", "hi-IN", "kn-IN"]
language_menu = tk.OptionMenu(root, language_var, *language_options)
language_menu.config(font=("Arial", 12), bg="white", fg="black")
language_menu.place(relx=0.5, rely=0.55, anchor="center")

# Buttons
button_listen = tk.Button(root, text="🎤", font=("Arial", 20, "bold"), bg="purple", fg="white", command=start_recognition, width=4, height=2)
button_listen.orig_color = "purple"
button_listen.place(relx=0.4, rely=0.75, anchor="center")

button_speak = tk.Button(root, text="🔊", font=("Arial", 20, "bold"), bg="blue", fg="white", command=lambda: speak_text(recognized_text), width=4, height=2)
button_speak.orig_color = "blue"
button_speak.place(relx=0.2, rely=0.75, anchor="center")

button_save = tk.Button(root, text="💾", font=("Arial", 20, "bold"), bg="green", fg="white", command=save_text, width=4, height=2)
button_save.orig_color = "green"
button_save.place(relx=0.6, rely=0.75, anchor="center")

button_clear = tk.Button(root, text="🗑", font=("Arial", 20, "bold"), bg="red", fg="white", command=clear_text, width=4, height=2)
button_clear.orig_color = "red"
button_clear.place(relx=0.8, rely=0.75, anchor="center")

# Hover effect
for button in [button_listen, button_speak, button_save, button_clear]:
    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)

root.mainloop()