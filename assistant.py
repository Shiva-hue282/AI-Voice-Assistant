import time
import sounddevice as sd
import speech_recognition as sr
import pyttsx3

from commands import handle_command


class VoiceAssistant:
    """
    Microphone capture uses sounddevice (avoids the PyAudio build problem).
    Speech-to-text still uses SpeechRecognition's AudioData and recognizer.
    """

    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 175)
        self.engine.setProperty("volume", 1.0)
        self.sample_rate = 16000
        self.channels = 1
        self.running = True

    def speak(self, message):
        print(f"Assistant: {message}")
        self.engine.say(message)
        self.engine.runAndWait()

    def listen(self):
        print("\nListening... (say 'stop assistant' to exit)")
        try:
            # Record short chunks so the assistant can continuously listen.
            recording = sd.rec(
                int(6 * self.sample_rate),
                samplerate=self.sample_rate,
                channels=self.channels,
                dtype="int16"
            )
            sd.wait()
            raw_audio = recording.tobytes()
            audio = sr.AudioData(raw_audio, self.sample_rate, 2)
            try:
                phrase = self.recognizer.recognize_google(audio, language="en-IN")
                print(f"You: {phrase}")
                return phrase.strip()
            except sr.UnknownValueError:
                return ""
            except sr.RequestError as exc:
                self.speak(f"Speech recognition service error: {exc}")
                time.sleep(1)
                return ""
        except Exception as exc:
            self.speak(
                f"Microphone error: {exc}. Check your microphone permission and input device."
            )
            time.sleep(2)
            return ""

    def run(self):
        self.speak("Hello! Your AI voice assistant is ready. Say help for examples.")
        try:
            devices = sd.query_devices()
            if not devices:
                self.speak("No audio devices were found.")
                return
        except Exception as exc:
            self.speak(f"Audio setup failed: {exc}")
            return

        while self.running:
            command = self.listen()
            if not command:
                continue
            response, keep_running = handle_command(command)
            self.speak(response)
            self.running = keep_running

        self.speak("Goodbye!")
