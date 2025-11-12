# Example TTS Integration
from elevenlabs import generate, play

def speak_text(text):
    audio = generate(text=text, voice="Bella")
    play(audio)
