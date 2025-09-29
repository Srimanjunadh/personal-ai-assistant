import win32com.client as wincl

speaker = wincl.Dispatch("SAPI.SpVoice")
speaker.Speak("Hello, this is a direct Windows voice test.")
