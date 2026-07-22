"""
tts.py
Handles converting text responses into spoken audio.
"""

import pyttsx3
def synthesize_speech(text):
    """
    Converts text to speech and returns audio bytes (for web playback).
    """
    if not text:
        return None
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)
        engine.setProperty('rate', 175)
        engine.setProperty('volume', 1.0)
        filename = "response.wav"
        engine.save_to_file(text, filename)
        engine.runAndWait()
        engine.stop()
        with open(filename, "rb") as f:
            audio_bytes = f.read()
        return audio_bytes
    except Exception as e:
        print(f"⚠️  TTS error: {e}")
        return None

def speak(text):
    """
    Converts the given text into speech and plays it aloud.
    """
    if not text:
        return

    try:
        engine = pyttsx3.init()

        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)  # explicitly set voice - fixes silent no-op issue

        engine.setProperty('rate', 175)
        engine.setProperty('volume', 1.0)

        print(f"🔊 Assistant: {text}")
        engine.say(text)
        engine.runAndWait()
        engine.stop()

    except Exception as e:
        print(f"⚠️  TTS error: {e}")
        print(f"(Text-only fallback) Assistant: {text}")