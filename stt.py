"""
stt.py
Handles capturing audio from the microphone and converting it to text.
"""

import speech_recognition as sr
import io
def transcribe_audio_bytes(audio_bytes):
    """
    Converts recorded browser audio (bytes) into text.
    Used for the web (Streamlit) version.
    """
    audio_file = io.BytesIO(audio_bytes)
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio_data = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio_data)
        print(f"🗣️  You said: {text}")
        return text
    except sr.UnknownValueError:
        print("⚠️  Could not understand audio.")
        return None
    except sr.RequestError as e:
        print(f"⚠️  STT service error: {e}")
        return None

def listen_and_transcribe(timeout=5, phrase_time_limit=10):
    """
    Listens to the microphone and converts speech to text.
    Returns the transcribed text, or None if nothing usable was captured.
    """
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n🎙️  Listening... (speak now)")
        # Calibrates against background noise for 1 second before recording
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(
                source, timeout=timeout, phrase_time_limit=phrase_time_limit
            )
        except sr.WaitTimeoutError:
            print("⚠️  No speech detected within timeout.")
            return None

    try:
        text = recognizer.recognize_google(audio)
        print(f"🗣️  You said: {text}")
        return text

    except sr.UnknownValueError:
        print("⚠️  Could not understand audio. Please try again.")
        return None

    except sr.RequestError as e:
        print(f"⚠️  STT service error: {e}")
        return None