# 🎙️ Text to Speech Converter (Flask + gTTS)

A web-based Text-to-Speech (TTS) Converter that transforms user input
text into natural-sounding speech using Google Text-to-Speech (gTTS).

## 🚀 Features

-   Convert text into speech instantly\
-   Multiple English accents support\
-   Fast audio generation\
-   In-browser audio playback\
-   REST API using Flask

## 🛠️ Tech Stack

-   Backend: Flask (Python)
-   Frontend: HTML, Tailwind CSS, JavaScript
-   TTS Engine: gTTS
-   Data Handling: Base64 Encoding

## 📂 Project Structure

TTSProject/ │ ├── app.py ├── text_to_speech/ ├── templates/ │ └──
index.html ├── artifact/ └── requirements.txt

## ⚙️ Installation

``` bash
git clone https://github.com/your-username/tts-project.git
cd tts-project
python -m venv ttsEnv
ttsEnv\Scripts\activate
pip install -r requirements.txt
```

## ▶️ Run

``` bash
python app.py
```

Open: http://127.0.0.1:5000

## 🔄 API

POST /predict

Request: { "data": "Hello world", "accent": "co.uk" }

Response: { "data": "`<base64-audio>`{=html}" }

## 👨‍💻 Author

Biswajit Adak
