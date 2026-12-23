# YouTube Video Downloader Using Voice Commands

A Python-based project that allows users to download YouTube videos using voice commands. It uses speech recognition to understand user instructions and text-to-speech to provide audio feedback.

## Features

- Voice-based interaction.
- Speech recognition for user commands.
- Text-to-speech audio responses.
- Download videos using `yt-dlp`.
- Supports entering a video URL through speech or clipboard.
- Saves downloaded videos in a local downloads folder.

## Technologies Used

- Python 3
- SpeechRecognition
- PyAudio
- pyttsx3
- yt-dlp
- Pyperclip

## Project Structure

```text
YouTube-Downloader-Voice-Command-Project/
│
├── downloads/
├── voice_youtube_downloader.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/24A31A0598/YOUTUBE-VIDEO-DOWNLOADER-USING-VOICE-COMMANDS.git
```

### 2. Navigate to the project folder

```bash
cd YOUTUBE-VIDEO-DOWNLOADER-USING-VOICE-COMMANDS
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the project

```bash
python voice_youtube_downloader.py
```

## How It Works

1. Start the Python application.
2. Speak the command `download`.
3. Choose `clipboard` or `speak` when prompted.
4. Provide the YouTube video URL.
5. The application processes the URL and attempts to download the video.
6. The downloaded file is saved in the `downloads` folder.

## Requirements

- Python 3 installed.
- Working microphone.
- Internet connection.
- Required Python packages.
- Linux audio dependencies may be needed for microphone and speech output.

## Disclaimer

This project is intended for educational purposes. Download only content you own or have permission to download, and follow the applicable platform terms and copyright laws.

## Author

**Sai Prasanna Virodhula**

GitHub: [@24A31A0598](https://github.com/24A31A0598)