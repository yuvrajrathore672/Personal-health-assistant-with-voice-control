import io
from dotenv import load_dotenv
load_dotenv()
from groq import Groq
from gtts import gTTS

client = Groq()

def speech_to_text(audio):
    result = client.audio.transcriptions.create(
        file=('voice.wav',audio),
        model="whisper-large-v3-turbo")
    return result.text.strip()

def text_to_speech(text):
    buffer = io.BytesIO()
    gTTS(text=text,lang='en').write_to_fp(buffer)
    return buffer.getvalue()

