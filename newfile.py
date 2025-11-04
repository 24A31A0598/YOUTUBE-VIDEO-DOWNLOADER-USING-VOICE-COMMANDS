"""
Voice-controlled YouTube downloader
Commands (speak):
 - "download"         -> then either say the URL or say "clipboard" to use clipboard content
 - "exit" or "quit"   -> exits the program

Dependencies:
 pip install pytube SpeechRecognition pyttsx3 pyperclip pyaudio
"""

import os
import sys
import threading
import time

import pyperclip
import speech_recognition as sr
import pyttsx3
from pytube import YouTube

# ---- Configuration ----
DOWNLOAD_DIR = os.path.join(os.path.expanduser("~"), "Downloads", "YouTube")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# ---- Helpers ----
engine = pyttsx3.init()
def speak(text):
    print("SPEAK:", text)
    engine.say(text)
    engine.runAndWait()

recognizer = sr.Recognizer()
mic = sr.Microphone()

def listen(timeout=5, phrase_time_limit=8):
    """Listen from microphone and return recognized text or None."""
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.6)
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        except sr.WaitTimeoutError:
            return None
    try:
        text = recognizer.recognize_google(audio)
        return text.lower()
    except sr.UnknownValueError:
        return None
    except sr.RequestError as e:
        print("Speech recognition request error:", e)
        return None

# Pytube progress callback
def on_progress(stream, chunk, bytes_remaining):
    total = stream.filesize
    bytes_downloaded = total - bytes_remaining
    percent = bytes_downloaded / total * 100
    sys.stdout.write(f"\rDownloading... {percent:05.2f}%")
    sys.stdout.flush()

def download_video(url, dest=DOWNLOAD_DIR):
    try:
        yt = YouTube(url, on_progress_callback=on_progress)
    except Exception as e:
        speak("Failed to fetch video info.")
        print("Error creating YouTube object:", e)
        return False

    speak(f"Title detected: {yt.title}")
    print(f"Title: {yt.title}")
    # pick highest progressive stream (contains audio+video)
    stream = yt.streams.filter(progressive=True, file_extension="mp4").order_by('resolution').desc().first()
    if not stream:
        speak("No progressive mp4 stream available. Trying audio or separate streams.")
        stream = yt.streams.get_highest_resolution()

    try:
        print()
        out_path = stream.download(output_path=dest)
        print("\nDownload finished:", out_path)
        speak("Download complete.")
        return True
    except Exception as e:
        print("Download error:", e)
        speak("Download failed.")
        return False

# ---- Main loop ----
def main():
    speak("Voice YouTube downloader started. Say 'download' to begin or 'exit' to quit.")
    print("Listening for commands: 'download' or 'exit'...")

    while True:
        print("\nAwaiting command...")
        cmd = listen(timeout=6, phrase_time_limit=5)  # short listen for single word
        if cmd is None:
            print("Didn't catch that. Say 'download' or 'exit'.")
            continue

        print("Heard:", cmd)
        if "exit" in cmd or "quit" in cmd or "stop" in cmd:
            speak("Exiting. Goodbye.")
            break

        if "download" in cmd:
            speak("Do you want to use the clipboard or speak the URL? Say 'clipboard' to use clipboard, or say 'speak' to speak the link.")
            sub = listen(timeout=5, phrase_time_limit=4)
            if sub and "clipboard" in sub:
                url = pyperclip.paste().strip()
                if url == "":
                    speak("Clipboard is empty. Please copy the YouTube link and try again.")
                    print("Clipboard empty.")
                    continue
                speak("Using URL from clipboard.")
            else:
                speak("Please say the full YouTube URL now.")
                url_spoken = listen(timeout=8, phrase_time_limit=8)
                if url_spoken is None:
                    speak("I didn't hear a URL. Try again.")
                    continue
                # spoken urls sometimes contain spaces; try common replacements
                url = url_spoken.replace(" ", "").strip()
                speak(f"I heard: {url}")
                print("Spoken URL:", url)

            # Very simple validation
            if not (url.startswith("http://") or url.startswith("https://")) or "youtube" not in url:
                speak("The provided text does not look like a YouTube URL. Please check and try again.")
                print("Invalid URL:", url)
                continue

            speak("Starting download. I'll notify when it's finished.")
            # run download in same thread (could thread if you want non-blocking)
            success = download_video(url)
            if success:
                speak(f"Saved to {DOWNLOAD_DIR}.")
            else:
                speak("Download failed. Check console for details.")

        else:
            print("Unrecognized command. Say 'download' or 'exit'.")

if _name_ == "_main_":
    try:
        main()
    except KeyboardInterrupt:
        speak("Interrupted. Exiting.")
        print("\nUser interrupted. Bye.")