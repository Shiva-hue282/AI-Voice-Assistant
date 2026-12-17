# AI Voice Assistant — Internship Project

This Python desktop voice assistant continuously records microphone audio, converts it to text with the **SpeechRecognition** library, runs supported browser/desktop automation actions, and speaks replies with **pyttsx3**.

## Important: why this version does not install PyAudio

The microphone is captured with `sounddevice`, then passed to `speech_recognition.AudioData` and the SpeechRecognition recognizer. This avoids PyAudio's Windows C++ build issue while retaining SpeechRecognition for speech-to-text and pyttsx3 for text-to-speech.

## Features

- Continuous microphone listening.
- Speech-to-text through SpeechRecognition (`recognize_google`).
- Spoken responses through pyttsx3.
- Google search from spoken topics and questions.
- Open Google, YouTube, browser, Notepad, Calculator, VS Code and File Explorer (where available).
- YouTube song search from requests such as "play [song]".
- Time and date responses.
- Multiple phrasings for supported intents.
- Safe allow-list: it does not execute arbitrary spoken shell commands.

## Recommended Windows setup

Use Python 3.11, 3.12 or 3.13 (64-bit recommended). Open PowerShell in this project folder.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If Python 3.12 is not installed, use an installed supported version, for example `py -3.13 -m venv .venv`.

## Run

```powershell
python main.py
```

Allow microphone access in Windows if prompted. Speak clearly after the "Listening..." message. Say **stop assistant** to exit.

## Example commands

- "Open Google" / "Go to Google"
- "Search for Python decorators"
- "Look up machine learning"
- "Explain artificial intelligence"
- "Open YouTube"
- "Play Believer by Imagine Dragons"
- "Open Notepad"
- "Launch Calculator"
- "Open VS Code"
- "Open File Explorer"
- "What time is it?"
- "What is today's date?"
- "Help"
- "Stop assistant"

## Notes and limitations

- Speech recognition uses Google's online recognition endpoint through SpeechRecognition, so internet access is required.
- Recognition quality depends on microphone quality, background noise and language/accent settings. The default recognition language is `en-IN`; change `language="en-IN"` in `assistant.py` if needed.
- A general question is sent to Google Search; this project is not a generative AI chatbot and does not automatically understand or execute every possible request.
- "Play a song" opens YouTube search results. The user selects the result; the program does not bypass YouTube controls.
- Application launch availability depends on the operating system and installed applications.
- Never allow unrestricted voice-to-shell execution. This project deliberately uses an allow-list for safety.

## Troubleshooting

### No microphone / PortAudio error
- Check Windows Settings > Privacy & security > Microphone.
- Close other applications using the microphone.
- Run `python -m sounddevice` to list available audio devices.
- If the wrong microphone is selected, set `sd.default.device` in `assistant.py` to the input device index shown by the command above.

### No spoken response
Check Windows sound output and volume. `pyttsx3` uses installed system voices.

### Speech recognition service error
Check internet access. Google recognition is online.

## Project structure

```text
AI_Voice_Assistant_Full_Project/
├── main.py
├── assistant.py
├── commands.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_commands.py
```

## Test command logic

```powershell
python -m unittest discover -s tests
```
