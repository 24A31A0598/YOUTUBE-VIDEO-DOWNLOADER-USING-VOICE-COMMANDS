
import os
import re
import pyperclip
import speech_recognition as sr
import pyttsx3
import yt_dlp

# Project download folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOAD_FOLDER = os.path.join(BASE_DIR, "downloads")

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

# Initialize speech engine and recognizer
engine = pyttsx3.init()
recognizer = sr.Recognizer()


def speak(message):
    """Convert text into speech."""
    print("Assistant:", message)
    engine.say(message)
    engine.runAndWait()


def listen():
    """Listen to the microphone and recognize speech."""
    try:
        with sr.Microphone() as source:
            print("\nListening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(
                source,
                timeout=8,
                phrase_time_limit=12
            )

        text = recognizer.recognize_google(audio)
        print("You:", text)
        return text.lower()

    except sr.WaitTimeoutError:
        speak("I did not hear anything. Please try again.")
    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
    except Exception as error:
        print("Microphone error:", error)
        speak("There was a microphone problem.")

    return ""


def get_video_url():
    """Get the video URL from clipboard or voice."""

    speak("Say clipboard to use the copied link, or say speak to tell me the link.")

    choice = listen()

    if "clipboard" in choice:
        try:
            url = pyperclip.paste().strip()
            print("Clipboard URL:", url)
            return url
        except Exception as error:
            print("Clipboard error:", error)
            speak("Unable to read clipboard.")
            return ""

    elif "speak" in choice:
        speak("Please say the YouTube video URL.")
        spoken_url = listen()

        url = spoken_url.replace(" ", "")
        url = url.replace("dot", ".")
        url = url.replace("slash", "/")
        url = url.replace("questionmark", "?")
        url = url.replace("equals", "=")

        return url

    else:
        speak("Invalid choice. Please try again.")
        return ""


def is_valid_youtube_url(url):
    """Check whether the URL belongs to YouTube."""

    pattern = r"^(https?://)?(www\.|m\.)?(youtube\.com|youtu\.be)/.+"

    return bool(re.match(pattern, url, re.IGNORECASE))


def download_video(url):
    """Download a YouTube video using yt-dlp."""

    if not is_valid_youtube_url(url):
        speak("Invalid YouTube URL. Please provide a valid link.")
        return

    options = {
        "format": "best[ext=mp4]/best",
        "outtmpl": os.path.join(
            DOWNLOAD_FOLDER,
            "%(title)s.%(ext)s"
        ),
        "noplaylist": True,
        "quiet": True,
        "retries": 3
    }

    try:
        speak("Your video download is starting.")

        with yt_dlp.YoutubeDL(options) as downloader:
            downloader.download([url])

        speak("Video downloaded successfully.")

    except Exception as error:
        print("Download error:", error)
        speak("Sorry, the video could not be downloaded.")


def main():
    """Main program."""

    speak("Welcome to the voice controlled YouTube downloader.")

    while True:
        speak("Say download to download a video, or exit to close the program.")

        command = listen()

        if "download" in command:
            url = get_video_url()

            if url:
                download_video(url)

        elif any(word in command for word in ["exit", "quit", "stop"]):
            speak("Thank you. Closing the downloader.")
            break

        else:
            speak("Command not recognized. Please try again.")


if __name__ == "__main__":
    main()
