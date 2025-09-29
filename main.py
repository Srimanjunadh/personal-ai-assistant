# import speech_recognition as sr
# import pyttsx3
# import sys
# import signal
# import threading
# import queue
# import webbrowser
# import os
# import subprocess

# # === Flags ===
# speech_queue = queue.Queue()
# stop_speaking_flag = threading.Event()
# shutdown_flag = threading.Event()

# # === Background speech worker ===
# def speech_worker():
#     engine = pyttsx3.init()
#     engine.setProperty('rate', 170)
#     engine.setProperty('volume', 1)

#     while not shutdown_flag.is_set():
#         try:
#             text = speech_queue.get(timeout=0.1)
#         except queue.Empty:
#             continue

#         stop_speaking_flag.clear()
#         engine.say(text)
#         engine.startLoop(False)
#         while engine.isBusy():
#             if stop_speaking_flag.is_set():
#                 engine.stop()
#                 break
#             engine.iterate()
#         engine.endLoop()

# def speak(text):
#     print(f"JARVIS: {text}")
#     speech_queue.put(text)

# def stop_speaking():
#     stop_speaking_flag.set()

# threading.Thread(target=speech_worker, daemon=True).start()

# # === Shutdown handler (Ctrl+C) ===
# def handle_exit(sig=None, frame=None):
#     print("\n[!] Shutting down JARVIS...")
#     shutdown_flag.set()
#     speak("Goodbye, shutting down.")
#     sys.exit(0)

# signal.signal(signal.SIGINT, handle_exit)

# # === Listen function ===
# def listen(timeout=None, phrase_time_limit=None):
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         try:
#             audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
#             command = r.recognize_google(audio, language="en-US").lower()
#             print(f"You said: {command}")
#             return command
#         except sr.WaitTimeoutError:
#             return ""
#         except sr.UnknownValueError:
#             return ""
#         except sr.RequestError:
#             speak("Sorry, I can't reach the speech service right now.")
#             return ""

# # === System commands ===
# def open_app(app_name):
#     try:
#         if app_name == "notepad":
#             os.system("notepad")
#         elif app_name == "calculator":
#             os.system("calc")
#         elif app_name == "chrome":
#             os.system("start chrome")
#         elif app_name == "vscode":
#             os.system("code")
#         else:
#             speak(f"Sorry, I don't know how to open {app_name}")
#     except Exception as e:
#         speak(f"Failed to open {app_name}. Error: {str(e)}")

# # === Command handler ===
# def handle_command(command):
#     if "shutdown" in command:
#         handle_exit()

#     elif "enough" in command:
#         stop_speaking()
#         return

#     elif "open youtube" in command:
#         speak("Opening YouTube.")
#         webbrowser.open("https://www.youtube.com")

#     elif "open whatsapp" in command:
#         speak("Opening WhatsApp.")
#         webbrowser.open("https://web.whatsapp.com")

#     elif "search" in command:
#         query = command.replace("search", "").strip()
#         if query:
#             speak(f"Searching Google for {query}")
#             webbrowser.open(f"https://www.google.com/search?q={query}")
#         else:
#             speak("What do you want me to search for?")

#     elif "open notepad" in command:
#         speak("Opening Notepad.")
#         open_app("notepad")

#     elif "open calculator" in command:
#         speak("Opening Calculator.")
#         open_app("calculator")

#     elif "open chrome" in command:
#         speak("Opening Google Chrome.")
#         open_app("chrome")

#     elif "open vs code" in command or "open vscode" in command:
#         speak("Opening Visual Studio Code.")
#         open_app("vscode")

#     else:
#         speak(f"You said: {command}")

# # === Main loop ===
# if __name__ == "__main__":
#     speak("Jarvis online. Say 'Hey Jarvis' to power on.")

#     active = False  # Wake mode

#     while True:
#         command = listen(timeout=5, phrase_time_limit=4)

#         if not command:
#             continue

#         if not active and "hey jarvis" in command:
#             active = True
#             speak("Welcome sir, how was your day?")
#             continue

#         if active:
#             handle_command(command)
# import speech_recognition as sr
# import pyttsx3
# import sys
# import signal
# import threading
# import queue
# import webbrowser
# import os
# import subprocess
# from openai import OpenAI
# import os

# client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

# # === Flags ===
# speech_queue = queue.Queue()
# stop_speaking_flag = threading.Event()
# shutdown_flag = threading.Event()

# # === Background speech worker ===
# def speech_worker():
#     engine = pyttsx3.init()
#     engine.setProperty('rate', 170)
#     engine.setProperty('volume', 1)

#     while not shutdown_flag.is_set():
#         try:
#             text = speech_queue.get(timeout=0.1)
#         except queue.Empty:
#             continue

#         stop_speaking_flag.clear()
#         engine.say(text)
#         engine.startLoop(False)
#         while engine.isBusy():
#             if stop_speaking_flag.is_set():
#                 engine.stop()
#                 break
#             engine.iterate()
#         engine.endLoop()

# def speak(text):
#     print(f"JARVIS: {text}")
#     speech_queue.put(text)

# def stop_speaking():
#     stop_speaking_flag.set()

# threading.Thread(target=speech_worker, daemon=True).start()

# # === Shutdown handler ===
# def handle_exit(sig=None, frame=None):
#     print("\n[!] Shutting down JARVIS...")
#     shutdown_flag.set()
#     speak("Goodbye, shutting down.")
#     sys.exit(0)

# signal.signal(signal.SIGINT, handle_exit)

# # === Listen function ===
# def listen(timeout=None, phrase_time_limit=None):
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         try:
#             audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
#             command = r.recognize_google(audio, language="en-US").lower()
#             print(f"You said: {command}")
#             return command
#         except sr.WaitTimeoutError:
#             return ""
#         except sr.UnknownValueError:
#             return ""
#         except sr.RequestError:
#             speak("Sorry, I can't reach the speech service right now.")
#             return ""

# # === Ask AI for answers ===
# def ask_ai(question):
#     try:
#         response = client.chat.completions.create(
#             model="gpt-4o-mini",
#             messages=[{"role": "user", "content": question}],
#             temperature=0.7
#         )
#         return response.choices[0].message.content.strip()
#     except Exception as e:
#         return "Sorry, I had an issue answering that."

# # === System commands ===
# def open_app(app_name):
#     try:
#         if app_name == "notepad":
#             os.system("notepad")
#         elif app_name == "calculator":
#             os.system("calc")
#         elif app_name == "chrome":
#             os.system("start chrome")
#         elif app_name == "vscode":
#             os.system("code")
#         elif app_name == "vlc":
#             os.system("start vlc")
#         elif app_name == "explorer" or app_name == "file explorer" or app_name == "file manager":
#             os.system("explorer")
#         else:
#             speak(f"Sorry, I don't know how to open {app_name}")
#     except Exception as e:
#         speak(f"Failed to open {app_name}. Error: {str(e)}")

# def open_folder(path):
#     if os.path.exists(path):
#         os.startfile(path)
#         speak(f"Opening {path}")
#     else:
#         speak(f"Sorry, I cannot find {path}")

# # === Command handler ===
# def handle_command(command):
#     if "shutdown" in command:
#         handle_exit()

#     elif "enough" in command or "stop" in command:
#         speak("Okay, stopping.")
#         stop_speaking()
#         return

#     elif "open youtube" in command:
#         speak("Opening YouTube.")
#         webbrowser.open("https://www.youtube.com")

#     elif "open whatsapp" in command:
#         speak("Opening WhatsApp.")
#         webbrowser.open("https://web.whatsapp.com")

#     elif "search" in command:
#         query = command.replace("search", "").strip()
#         if query:
#             speak(f"Searching Google for {query}")
#             webbrowser.open(f"https://www.google.com/search?q={query}")
#         else:
#             speak("What do you want me to search for?")

#     elif "open notepad" in command:
#         speak("Opening Notepad.")
#         open_app("notepad")

#     elif "open calculator" in command:
#         speak("Opening Calculator.")
#         open_app("calculator")

#     elif "open chrome" in command:
#         speak("Opening Google Chrome.")
#         open_app("chrome")

#     elif "open vs code" in command or "open vscode" in command:
#         speak("Opening Visual Studio Code.")
#         open_app("vscode")

#     elif "open vlc" in command or "vlc player" in command:
#         speak("Opening VLC media player.")
#         open_app("vlc")

#     elif "open file explorer" in command or "open file manager" in command:
#         speak("Opening File Explorer.")
#         open_app("explorer")

#     elif "open d drive" in command:
#         open_folder("D:\\")

#     elif "open movies" in command:
#         open_folder("D:\\Movies")  # Change this path if needed

#     elif "open edge" in command or "open microsoft edge" in command:
#         speak("Opening Microsoft Edge.")
#         os.system("start msedge")

#     elif "open microsoft store" in command or "open store" in command:
#         speak("Opening Microsoft Store.")
#         os.system("start ms-windows-store:")

#     elif "open google" in command:
#         speak("Opening Google.")
#         webbrowser.open("https://www.google.com")

#     else:
#         # If it's not a command → ask AI
#         answer = ask_ai(command)
#         speak(answer)

# # === Main loop ===
# if __name__ == "__main__":
#     speak("Jarvis online. Say 'Hey Jarvis' to power on.")

#     active = False  # Wake mode

#     while True:
#         command = listen(timeout=5, phrase_time_limit=4)

#         if not command:
#             continue

#         if not active and "hey jarvis" in command:
#             active = True
#             speak("Welcome sir, how was your day?")
#             continue

#         if active:
#             handle_command(command)
# 
# import os
# import webbrowser
# import datetime
# import pyttsx3
# import speech_recognition as sr
# import wikipedia
# import pywhatkit

# # Initialize text-to-speech
# engine = pyttsx3.init()
# voices = engine.getProperty("voices")
# engine.setProperty("voice", voices[0].id)  # Use system default voice
# engine.setProperty("rate", 170)  # Speed of speech

# def speak(audio):
#     print(f"JARVIS: {audio}")
#     engine.say(audio)
#     engine.runAndWait()

# def wish_me():
#     hour = int(datetime.datetime.now().hour)
#     if 0 <= hour < 12:
#         speak("Good Morning!")
#     elif 12 <= hour < 18:
#         speak("Good Afternoon!")
#     else:
#         speak("Good Evening!")
#     speak("Hello, I am Jarvis. How can I help you?")

# def take_command():
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         r.pause_threshold = 1
#         try:
#             audio = r.listen(source, timeout=5, phrase_time_limit=7)
#             print("Recognizing...")
#             query = r.recognize_google(audio, language="en-in")
#             print(f"You: {query}")
#             return query.lower()
#         except sr.WaitTimeoutError:
#             speak("Please say that again.")
#             return "none"
#         except sr.UnknownValueError:
#             speak("Sorry, I didn't catch that.")
#             return "none"
#         except sr.RequestError:
#             speak("Sorry, my speech service is down.")
#             return "none"

# def execute_command(query):
#     # Wikipedia search
#     if "wikipedia" in query:
#         try:
#             speak("Searching Wikipedia...")
#             query = query.replace("wikipedia", "")
#             results = wikipedia.summary(query, sentences=2)
#             speak("According to Wikipedia")
#             speak(results)
#         except:
#             speak("Sorry, I couldn't find anything on Wikipedia.")

#     # Open YouTube
#     elif "open youtube" in query and "play" not in query:
#         speak("Opening YouTube")
#         webbrowser.open("https://youtube.com")

#     # Play songs on YouTube
#     elif "play" in query and "youtube" in query:
#         song = query.replace("play", "").replace("on youtube", "").strip()
#         if song:
#             speak(f"Playing {song} on YouTube")
#             pywhatkit.playonyt(song)
#         else:
#             speak("Please tell me which song to play.")

#     # Open Google
#     elif "open google" in query:
#         speak("Opening Google")
#         webbrowser.open("https://google.com")

#     # Open WhatsApp (Web version to avoid exe issues)
#     elif "open whatsapp" in query:
#         speak("Opening WhatsApp Web")
#         webbrowser.open("https://web.whatsapp.com/")

#     # Open Notepad
#     elif "open notepad" in query:
#         speak("Opening Notepad")
#         os.system("notepad.exe")

#     # Open Chrome
#     elif "open chrome" in query:
#         speak("Opening Chrome")
#         path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
#         if os.path.exists(path):
#             os.startfile(path)
#         else:
#             speak("Chrome is not installed in the default location.")

#     # Time
#     elif "time" in query:
#         str_time = datetime.datetime.now().strftime("%H:%M:%S")
#         speak(f"The time is {str_time}")

#     # Exit
#     elif "exit" in query or "quit" in query:
#         speak("Goodbye!")
#         exit()

#     else:
#         try:
#             # Fallback: Try Wikipedia summary
#             results = wikipedia.summary(query, sentences=1)
#             speak(results)
#         except:
#             speak("I am not sure about that. Try asking me on Wikipedia.")

# def main():
#     wish_me()
#     while True:
#         query = take_command()
#         if query == "none":
#             continue
#         execute_command(query)

# if __name__ == "__main__":
#     main()



# import os
# import webbrowser
# import datetime
# import pyttsx3
# import speech_recognition as sr
# import wikipedia
# import pywhatkit
# import re # For reliable text parsing (extracting percentages)

# # Libraries for Windows System Control
# import screen_brightness_control as sbc
# from comtypes import CLSCTX_ALL
# from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# # Initialize text-to-speech
# engine = pyttsx3.init()
# voices = engine.getProperty("voices")
# # Use system default voice (usually David or Zira on Windows)
# engine.setProperty("voice", voices[0].id)
# engine.setProperty("rate", 170)  # Speed of speech

# # ====================================================================
# # HELPER FUNCTIONS
# # ====================================================================

# def speak(audio):
#     """Speaks the text and prints it to the console."""
#     print(f"JARVIS: {audio}")
#     engine.say(audio)
#     engine.runAndWait()

# def extract_percent(query):
#     """Extracts a percentage number from a command string (e.g., 'to 50 percent')."""
#     # Pattern to find a number followed by '%' or preceded by 'to' or 'by'
#     match = re.search(r'(\d+)\s*%', query)
#     if match:
#         return int(match.group(1))
#     match = re.search(r'(?:to|by)\s*(\d+)\s*(?:percent|pc|percentage)?', query)
#     if match:
#         return int(match.group(1))
#     return None

# def get_volume_interface():
#     """Initializes and returns the pycaw volume interface."""
#     try:
#         devices = AudioUtilities.GetSpeakers()
#         interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
#         return interface.QueryInterface(IAudioEndpointVolume)
#     except Exception as e:
#         speak(f"Error accessing volume control: {e}")
#         return None

# def set_system_volume(level_percent):
#     """Sets the system master volume level (0-100%)."""
#     volume = get_volume_interface()
#     if volume:
#         try:
#             # SetMasterVolumeLevelScalar takes a float from 0.0 to 1.0
#             level_float = max(0.0, min(1.0, level_percent / 100.0))
#             volume.SetMasterVolumeLevelScalar(level_float, None)
#             speak(f"System volume set to {level_percent} percent.")
#         except Exception as e:
#             speak(f"Sorry, I ran into an error controlling the volume. {e}")

# def set_system_brightness(level_percent):
#     """Sets the screen brightness level (0-100%)."""
#     try:
#         # sbc.set_brightness works on Windows laptops with WMI support
#         level = max(0, min(100, level_percent))
#         sbc.set_brightness(level)
#         speak(f"Screen brightness set to {level} percent.")
#     except Exception as e:
#         speak(f"Sorry, I ran into an error controlling the brightness. Please check if 'screen-brightness-control' is installed and your display supports it.")

# # ====================================================================
# # VOICE INPUT/OUTPUT LOGIC (UNMODIFIED)
# # ====================================================================

# def wish_me():
#     hour = int(datetime.datetime.now().hour)
#     if 0 <= hour < 12:
#         speak("Good Morning!")
#     elif 12 <= hour < 18:
#         speak("Good Afternoon!")
#     else:
#         speak("Good Evening!")
#     speak("Hello, I am Jarvis. How can I help you?")

# def take_command():
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         r.pause_threshold = 1
#         try:
#             audio = r.listen(source, timeout=5, phrase_time_limit=7)
#             print("Recognizing...")
#             query = r.recognize_google(audio, language="en-in")
#             print(f"You: {query}")
#             return query.lower()
#         except sr.WaitTimeoutError:
#             return "none"
#         except sr.UnknownValueError:
#             speak("Sorry, I didn't catch that.")
#             return "none"
#         except sr.RequestError:
#             speak("Sorry, my speech service is down.")
#             return "none"

# # ====================================================================
# # COMMAND EXECUTION LOGIC (UPGRADED)
# # ====================================================================

# def execute_command(query):
#     # 1. System Volume Control
#     if "volume" in query or "sound" in query:
#         level = extract_percent(query)
#         if level is not None:
#             set_system_volume(level)
#             return

#         volume = get_volume_interface()
#         if volume:
#             current_volume_scalar = volume.GetMasterVolumeLevelScalar()
#             current_volume_percent = int(current_volume_scalar * 100)

#             if "up" in query or "increase" in query:
#                 new_level = min(100, current_volume_percent + 10)
#                 set_system_volume(new_level)
#             elif "down" in query or "decrease" in query:
#                 new_level = max(0, current_volume_percent - 10)
#                 set_system_volume(new_level)
#             elif "mute" in query or "silence" in query:
#                 set_system_volume(0)
#             else:
#                 speak("Please specify a volume level (like 'volume to 50 percent') or direction (up/down).")
#         return

#     # 2. System Brightness Control
#     elif "brightness" in query or "screen light" in query:
#         level = extract_percent(query)
#         if level is not None:
#             set_system_brightness(level)
#             return

#         try:
#             current_brightness = sbc.get_brightness()[0] if isinstance(sbc.get_brightness(), list) else sbc.get_brightness()
#         except Exception:
#              current_brightness = 50 # Default if reading fails

#         if "up" in query or "increase" in query:
#             new_level = min(100, current_brightness + 10)
#             set_system_brightness(new_level)
#         elif "down" in query or "decrease" in query:
#             new_level = max(0, current_brightness - 10)
#             set_system_brightness(new_level)
#         else:
#             speak("Please specify a brightness level (like 'brightness to 100 percent') or direction (up/down).")
#         return


#     # 3. Wikipedia search
#     elif "wikipedia" in query or ("what is" in query and len(query.split()) > 3):
#         try:
#             speak("Searching Wikipedia...")
#             query = query.replace("wikipedia", "").replace("what is", "").strip()
#             results = wikipedia.summary(query, sentences=2)
#             speak("According to Wikipedia")
#             speak(results)
#         except wikipedia.exceptions.PageError:
#             speak("Sorry, I couldn't find a Wikipedia page for that topic.")
#         except:
#             speak("Sorry, an error occurred during the Wikipedia search.")
#         return

#     # 4. Web Browser and Application Commands
#     elif "open youtube" in query and "play" not in query:
#         speak("Opening YouTube")
#         webbrowser.open("https://youtube.com")

#     elif "play" in query and "youtube" in query:
#         song = query.replace("play", "").replace("on youtube", "").strip()
#         if song:
#             speak(f"Playing {song} on YouTube")
#             pywhatkit.playonyt(song)
#         else:
#             speak("Please tell me which song to play.")

#     elif "open google" in query:
#         speak("Opening Google")
#         webbrowser.open("https://google.com")

#     elif "open whatsapp" in query:
#         speak("Opening WhatsApp Web")
#         webbrowser.open("https://web.whatsapp.com/")

#     elif "open notepad" in query:
#         speak("Opening Notepad")
#         os.system("notepad.exe")

#     elif "open chrome" in query:
#         speak("Opening Chrome")
#         path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
#         if os.path.exists(path):
#             os.startfile(path)
#         else:
#             speak("Chrome is not installed in the default location.")

#     elif "time" in query:
#         str_time = datetime.datetime.now().strftime("%H:%M:%S")
#         speak(f"The time is {str_time}")

#     elif "exit" in query or "quit" in query or "shutdown" in query:
#         speak("Goodbye!")
#         exit()

#     # 5. General Fallback
#     else:
#         # Fallback to general knowledge if it seems like a question
#         if len(query.split()) > 2 and not any(cmd in query for cmd in ["open", "volume", "brightness"]):
#             try:
#                 results = wikipedia.summary(query, sentences=1)
#                 speak(results)
#             except:
#                 speak("I am not sure about that. Try asking me a question or giving a specific command.")
#         else:
#             speak("I did not recognize that command. Try 'open notepad', 'set volume to 50%', or 'what is the capital of France'.")


# # ====================================================================
# # MAIN LOOP
# # ====================================================================

# def main():
#     wish_me()
#     while True:
#         query = take_command()
#         if query == "none":
#             continue
#         execute_command(query)

# if __name__ == "__main__":
#     main()


import os
import webbrowser
import datetime
import pyttsx3
import speech_recognition as sr
import wikipedia
import pywhatkit
import re # For reliable text parsing (extracting percentages)
import time # Added for small delays to fix audio conflict

# Libraries for Windows System Control
# NOTE: You MUST run 'pip install pycaw screen-brightness-control comtypes' 
# for these imports to work.
try:
    import screen_brightness_control as sbc
    from comtypes import CLSCTX_ALL
    from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
except ImportError:
    print("Warning: System control libraries not found. Run 'pip install pycaw screen-brightness-control comtypes'.")
    sbc = None
    IAudioEndpointVolume = None

# ====================================================================
# CONFIGURATION & INITIALIZATION
# ====================================================================

# Initialize text-to-speech
engine = pyttsx3.init()
try:
    voices = engine.getProperty("voices")
    # Use system default voice (usually David or Zira on Windows)
    engine.setProperty("voice", voices[0].id) 
except Exception as e:
    print(f"Warning: Could not set voice property. {e}")
    
engine.setProperty("rate", 170)  # Speed of speech

# ====================================================================
# HELPER FUNCTIONS
# ====================================================================

def speak(audio):
    """
    Speaks the text, prints it to the console, and includes a fix for
    pyttsx3 stopping after the first call by ensuring the engine is stopped 
    before queuing new speech.
    """
    print(f"JARVIS: {audio}")
    try:
        # Stop the engine's current utterance (if any) before starting a new one.
        # This is a common fix for the pyttsx3 'stops after first speak' bug.
        engine.stop() 
    except RuntimeError:
        # Catch if the engine is not running when stop() is called
        pass
        
    engine.say(audio)
    engine.runAndWait()

def extract_percent(query):
    """Extracts a percentage number from a command string (e.g., 'to 50 percent')."""
    # Pattern to find a number followed by '%' or preceded by 'to' or 'by'
    match = re.search(r'(\d+)\s*%', query)
    if match:
        return int(match.group(1))
    match = re.search(r'(?:to|by)\s*(\d+)\s*(?:percent|pc|percentage)?', query)
    if match:
        return int(match.group(1))
    return None

def get_volume_interface():
    """Initializes and returns the pycaw volume interface."""
    if IAudioEndpointVolume is None:
        return None
    try:
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        return interface.QueryInterface(IAudioEndpointVolume)
    except Exception as e:
        speak(f"Error accessing volume control: {e}")
        return None

def set_system_volume(level_percent):
    """Sets the system master volume level (0-100%)."""
    volume = get_volume_interface()
    if volume:
        try:
            # SetMasterVolumeLevelScalar takes a float from 0.0 to 1.0
            level_float = max(0.0, min(1.0, level_percent / 100.0))
            volume.SetMasterVolumeLevelScalar(level_float, None)
            speak(f"System volume set to {level_percent} percent.")
        except Exception as e:
            speak(f"Sorry, I ran into an error controlling the volume: {e}")
    else:
        speak("I cannot control the volume. Please check pycaw installation.")

def set_system_brightness(level_percent):
    """Sets the screen brightness level (0-100%)."""
    if sbc is None:
        speak("I cannot control the brightness. Please check screen-brightness-control installation.")
        return
    try:
        # sbc.set_brightness works on Windows laptops with WMI support
        level = max(0, min(100, level_percent))
        sbc.set_brightness(level)
        speak(f"Screen brightness set to {level} percent.")
    except Exception as e:
        speak(f"Sorry, I ran into an error controlling the brightness: {e}")

def close_application(query_app):
    """Closes an application by its executable name using taskkill."""
    # Maps user-friendly names to their executable process names
    app_map = {
        "notepad": "notepad.exe",
        "chrome": "chrome.exe",
        "browser": "chrome.exe", # Maps browser to chrome by default
        "calculator": "calc.exe",
        "edge": "msedge.exe",
        "spotify": "spotify.exe",
        "vlc": "vlc.exe"
    }
    
    # Try to find the closest match in the user query
    app_to_close = None
    for name, exe in app_map.items():
        if name in query_app:
            app_to_close = name
            break

    if app_to_close is None:
        speak("I am not sure which application you want to close.")
        return

    exe_name = app_map[app_to_close]
    
    # The command uses /IM (Image Name) and /F (Force close)
    command = f"taskkill /f /im {exe_name}"
    
    try:
        # os.system executes the command in the shell
        result = os.system(command)
        
        # taskkill returns 0 for success. Note: taskkill returns 128 if process not found
        if result == 0:
            speak(f"Successfully closed {app_to_close}.")
        elif result == 128:
            speak(f"I tried to close {app_to_close}, but it appears not to be running.")
        else:
            speak(f"I tried to close {app_to_close}, but the operation failed.")
            
    except Exception as e:
        speak(f"An unexpected system error occurred while trying to close {app_to_close}: {e}")


# ====================================================================
# VOICE INPUT/OUTPUT LOGIC
# ====================================================================

def wish_me():
    # Consolidated greeting into a single message to ensure pyttsx3 finishes
    hour = int(datetime.datetime.now().hour)
    greeting = ""
    if 0 <= hour < 12:
        greeting = "Good Morning!"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"
    
    full_message = f"{greeting} Hello, I am Jarvis. How can I help you?"
    speak(full_message)

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Calibrating microphone for ambient noise...")
        # CRITICAL FIX: Adjust the energy threshold to the surrounding noise level
        r.adjust_for_ambient_noise(source, duration=1) 
        print("Listening...")
        r.pause_threshold = 1
        try:
            # Added a short timeout and phrase limit to make the listening cycle faster
            audio = r.listen(source, timeout=4, phrase_time_limit=5)
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"You: {query}")
            return query.lower()
        except sr.WaitTimeoutError:
            # This is normal if nothing is said
            return "none"
        except sr.UnknownValueError:
            # User spoke, but Google couldn't understand
            speak("Sorry, I didn't catch that. Could you please repeat?")
            return "none"
        except sr.RequestError:
            # No internet connection or service issue
            speak("Sorry, my speech service is down.")
            return "none"

# ====================================================================
# COMMAND EXECUTION LOGIC (UPGRADED)
# ====================================================================

def execute_command(query):
    # 1. System Volume Control
    if "volume" in query or "sound" in query:
        level = extract_percent(query)
        if level is not None:
            set_system_volume(level)
            return

        volume = get_volume_interface()
        if volume:
            current_volume_scalar = volume.GetMasterVolumeLevelScalar()
            current_volume_percent = int(current_volume_scalar * 100)

            if "up" in query or "increase" in query:
                new_level = min(100, current_volume_percent + 10)
                set_system_volume(new_level)
            elif "down" in query or "decrease" in query:
                new_level = max(0, current_volume_percent - 10)
                set_system_volume(new_level)
            elif "mute" in query or "silence" in query:
                set_system_volume(0)
            elif "what is" in query or "status" in query:
                 speak(f"The current volume is {current_volume_percent} percent.")
            else:
                speak("Please specify a volume level or direction, such as 'volume to 50 percent' or 'volume up'.")
        return

    # 2. System Brightness Control
    elif "brightness" in query or "screen light" in query:
        level = extract_percent(query)
        if level is not None:
            set_system_brightness(level)
            return
        
        if sbc:
            try:
                # sbc.get_brightness returns a list on some systems
                current_brightness = sbc.get_brightness()[0] if isinstance(sbc.get_brightness(), list) else sbc.get_brightness()
            except Exception:
                 current_brightness = 50 # Default if reading fails

            if "up" in query or "increase" in query:
                new_level = min(100, current_brightness + 10)
                set_system_brightness(new_level)
            elif "down" in query or "decrease" in query:
                new_level = max(0, current_brightness - 10)
                set_system_brightness(new_level)
            elif "what is" in query or "status" in query:
                 speak(f"The current brightness is {current_brightness} percent.")
            else:
                speak("Please specify a brightness level or direction, such as 'brightness to 100 percent' or 'brightness down'.")
        return

    # 3. Close Application Command
    elif "close" in query or "terminate" in query or "shut down" in query:
        close_application(query)
        return


    # 4. Wikipedia search / General Knowledge
    elif "wikipedia" in query or ("what is" in query and len(query.split()) > 3) or ("who is" in query and len(query.split()) > 3):
        try:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "").replace("what is", "").replace("who is", "").strip()
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            speak(results)
        except wikipedia.exceptions.PageError:
            speak(f"Sorry, I couldn't find a Wikipedia page for '{query}'.")
        except:
            speak("Sorry, an error occurred during the Wikipedia search.")
        return

    # 5. Web Browser and Application Commands
    elif "open youtube" in query and "play" not in query:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "play" in query and "youtube" in query:
        song = query.replace("play", "").replace("on youtube", "").strip()
        if song:
            speak(f"Playing {song} on YouTube")
            pywhatkit.playonyt(song)
        else:
            speak("Please tell me which song to play.")

    elif "open google" in query:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open whatsapp" in query:
        speak("Opening WhatsApp Web")
        webbrowser.open("https://web.whatsapp.com/")

    elif "open notepad" in query:
        speak("Opening Notepad")
        os.system("notepad.exe")

    elif "open chrome" in query:
        speak("Opening Chrome")
        path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        if os.path.exists(path):
            os.startfile(path)
        else:
            speak("Chrome is not installed in the default location. Opening default browser instead.")
            webbrowser.open("https://google.com") # Fallback to default browser

    elif "time" in query:
        str_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {str_time}")

    elif "exit" in query or "quit" in query or "shutdown program" in query:
        speak("Goodbye!")
        engine.stop() # Explicitly stop the engine to prevent potential pyttsx3 cleanup error
        exit()

    # 6. Final General Fallback & Web Search 
    else:
        # If the command isn't recognized but is long enough to be a question/search query
        if len(query.split()) > 1: 
            speak(f"I don't have a specific command for that, but I can search Google for '{query}'. Opening your browser now.")
            try:
                # URL encodes the query automatically
                webbrowser.open(f"https://www.google.com/search?q={query}")
            except Exception as e:
                speak(f"Sorry, I failed to open your browser. Error: {e}")
        else:
            speak("I did not recognize that command. Try asking me a question or giving a specific command like 'open notepad', 'set volume to 50%', or 'close chrome'.")


# ====================================================================
# MAIN LOOP
# ====================================================================

def main():
    wish_me()
    time.sleep(0.5) # Added a short delay to prevent conflict between TTS and microphone initialization
    while True:
        query = take_command()
        if query == "none":
            # Silently continues the loop if no valid speech was detected (timeout or low confidence)
            continue
        execute_command(query)

if __name__ == "__main__":
    main()
