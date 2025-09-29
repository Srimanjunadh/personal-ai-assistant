import pyttsx3

# Force Windows speech API
engine = pyttsx3.init(driverName='sapi5')

# List voices
voices = engine.getProperty('voices')
print("Available voices:")
for i, voice in enumerate(voices):
    print(f"{i}: {voice.name} ({voice.id})")

# Set voice (try changing the index if 0 doesn't work)
engine.setProperty('voice', voices[0].id)

# Set rate & volume
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

# Test speech
print("Speaking now...")
engine.say("Hello, this is Jarvis speaking. Can you hear me?")
engine.runAndWait()
