"""Natural-language intent matching and allow-listed desktop/browser automation."""
import os
import platform
import shutil
import subprocess
import webbrowser
from urllib.parse import quote_plus


def open_application(name):
    system = platform.system()

    if name in ("notepad", "text editor"):
        if system == "Windows":
            subprocess.Popen(["notepad.exe"])
            return True
        if system == "Darwin":
            subprocess.Popen(["open", "-a", "TextEdit"])
            return True
        exe = shutil.which("gedit") or shutil.which("mousepad")
        if exe:
            subprocess.Popen([exe])
            return True

    if name in ("calculator", "calc"):
        if system == "Windows":
            subprocess.Popen(["calc.exe"])
            return True
        if system == "Darwin":
            subprocess.Popen(["open", "-a", "Calculator"])
            return True
        exe = shutil.which("gnome-calculator") or shutil.which("kcalc")
        if exe:
            subprocess.Popen([exe])
            return True

    if name in ("vscode", "visual studio code"):
        exe = shutil.which("code")
        if exe:
            subprocess.Popen([exe])
            return True

    if name in ("file explorer", "explorer"):
        if system == "Windows":
            subprocess.Popen(["explorer.exe"])
            return True
        if system == "Darwin":
            subprocess.Popen(["open", os.path.expanduser("~")])
            return True
        subprocess.Popen(["xdg-open", os.path.expanduser("~")])
        return True

    return False


def handle_command(raw):
    """Return (reply, continue_running). Supports varied natural phrasings."""
    text = " ".join(raw.lower().strip().split())
    if not text:
        return "I didn't hear a command. Please try again.", True

    if any(x in text for x in ("stop assistant", "exit assistant", "quit assistant",
                               "close assistant", "goodbye", "shut down assistant")):
        return "Stopping the assistant.", False

    if text in ("help", "commands", "what can you do", "show commands"):
        return (
            "You can ask me to open Google, YouTube, a browser, Notepad, Calculator, "
            "VS Code or File Explorer; search Google for a topic; play or find a song "
            "on YouTube; or ask me to tell you the time or date. Say stop assistant to exit.",
            True
        )

    if any(p in text for p in ("what time", "tell me the time", "current time")):
        from datetime import datetime
        return "The time is " + datetime.now().strftime("%I:%M %p"), True

    if any(p in text for p in ("what date", "today's date", "todays date", "what is the date")):
        from datetime import date
        return "Today is " + date.today().strftime("%A, %d %B %Y"), True

    # Search intents accept many ways of saying the request.
    search_prefixes = (
        "search google for ", "search for ", "google ", "look up ",
        "find information about ", "search the web for "
    )
    for prefix in search_prefixes:
        if text.startswith(prefix):
            query = text[len(prefix):].strip()
            if query:
                webbrowser.open("https://www.google.com/search?q=" + quote_plus(query))
                return f"Searching Google for {query}.", True

    if "open google" in text or "go to google" in text:
        webbrowser.open("https://www.google.com")
        return "Opening Google.", True

    if "open youtube" in text or "go to youtube" in text:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube.", True

    # Music intent: "play X", "find song X", "search YouTube for X".
    song_prefixes = ("play ", "play the song ", "find song ", "find the song ",
                     "search youtube for ", "look for the song ")
    for prefix in song_prefixes:
        if text.startswith(prefix):
            song = text[len(prefix):].strip()
            if song:
                webbrowser.open(
                    "https://www.youtube.com/results?search_query=" + quote_plus(song)
                )
                return f"I found YouTube search results for {song}.", True

    if "open browser" in text or "launch browser" in text or "open chrome" in text:
        chrome_names = {
            "Windows": ["chrome.exe"],
            "Darwin": ["Google Chrome"],
            "Linux": ["google-chrome", "chromium", "chromium-browser"]
        }.get(platform.system(), [])
        chrome = next((shutil.which(n) for n in chrome_names if shutil.which(n)), None)
        if chrome:
            subprocess.Popen([chrome])
        else:
            webbrowser.open("https://www.google.com")
        return "Opening your browser.", True

    app_phrases = {
    "notepad": (
        "open notepad",
        "launch notepad",
        "start notepad",
        "open text editor"
    ),

    "calculator": (
        "open calculator",
        "launch calculator",
        "start calculator",
        "open calc"
    ),

    "vscode": (
        "open vs code",
        "open vscode",
        "open visual studio code",
        "launch vscode"
    ),

    "file explorer": (
        "open file explorer",
        "open explorer",
        "open my files",
        "open files",
        "show my files",
        "show files",
        "open folders"
    )
}
    for app, phrases in app_phrases.items():
        if any(p in text for p in phrases):
            try:
                if open_application(app):
                    return f"Opening {app}.", True
                return f"I couldn't find {app} on this computer.", True
            except OSError as exc:
                return f"I couldn't open {app}: {exc}", True

    # General fallback: turn an unrecognized request into a Google search rather
    # than pretending the assistant understood or executing arbitrary commands.
    if text.startswith(("who is ", "what is ", "why ", "how ", "when ", "where ",
                        "explain ", "tell me about ")):
        webbrowser.open("https://www.google.com/search?q=" + quote_plus(text))
        return "I'll search the web for that question.", True

    return (
        "I don't have an action for that request yet. I can search the web for it "
        "if you say 'search for' followed by your topic, or say help for examples.",
        True
    )
