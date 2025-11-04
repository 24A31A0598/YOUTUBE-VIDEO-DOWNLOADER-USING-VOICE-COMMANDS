import speech_recognition as sr
import pyttsx3
from pytube import YouTube
import os

# Text-to-speech setup
engine = pyttsx3.init()

def speak(text):
    print(text)
    engine.say(text)
    engine.runAndWait()

# Voice input
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        speak("Say the YouTube link now")
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command
    except:
        speak("Sorry, I could not understand. Please try again.")
        return None

# Download video
def download_video(link):
    try:
        yt = YouTube(link)
        speak(f"Downloading {yt.title}")
        yt.streams.get_highest_resolution().download("Downloads")
        speak("Download completed!")
    except Exception as e:
        speak("Download failed.")
        print(e)

# Main
if __name__ == "__main__":
    if not os.path.exists("Downloads"):
        os.makedirs("Downloads")
    
    speak("Welcome to YouTube Video Downloader using Voice Commands")

    link = listen()
    if link:
        download_video(link)

    speak("Thank you for using the downloader.")