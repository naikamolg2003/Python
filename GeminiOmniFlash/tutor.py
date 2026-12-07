import asyncio
import io
import os
import traceback
import mss
import pyaudio
from PIL import Image
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# Audio & Video Settings required by Gemini Live API
FORMAT = pyaudio.paInt16
CHANNELS = 1
SEND_SAMPLE_RATE = 16000
RECEIVE_SAMPLE_RATE = 24000
CHUNK_SIZE = 1024

MODEL_ID = "gemini-live-2.5-flash-native-audio"

client = genai.Client(http_options={"api_version": "v1beta"})
pya = pyaudio.PyAudio()

audio_in_queue = asyncio.Queue()
out_queue = asyncio.Queue(maxsize=5)


async def listen_mic():
    """Captures 16kHz PCM audio from your microphone."""
    mic_info = pya.get_default_input_device_info()
    stream = await asyncio.to_thread(
        pya.open,
        format=FORMAT,
        channels=CHANNELS,
        rate=SEND_SAMPLE_RATE,
        input=True,
        input_device_index=mic_info["index"],
        frames_per_buffer=CHUNK_SIZE,
    )
    while True:
        data = await asyncio.to_thread(stream.read, CHUNK_SIZE, exception_on_overflow=False)
        await out_queue.put({"data": data, "mime_type": "audio/pcm;rate=16000"})


async def capture_screen():
    """Captures your primary monitor once per second as JPEG."""
    with mss.mss() as sct:
        monitor = sct.monitors[1]
        while True:
            sct_img = await asyncio.to_thread(sct.grab, monitor)
            img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")
            img.thumbnail((1024, 1024))
            buf = io.BytesIO()
            img.save(buf, format="JPEG", quality=80)
            await out_queue.put({"data": buf.getvalue(), "mime_type": "image/jpeg"})
            await asyncio.sleep(1.0)  # Live API processes up to 1 FPS


async def send_realtime(session):
    """Streams queued audio and screen frames to Gemini."""
    while True:
        msg = await out_queue.get()
        await session.send_realtime_input(
            media=types.Blob(data=msg["data"], mime_type=msg["mime_type"])
        )


async def receive_from_gemini(session):
    """Receives audio responses and handles barge-in interruptions."""
    while True:
        turn = session.receive()
        async for response in turn:
            if data := response.data:
                audio_in_queue.put_nowait(data)
            # Clear audio buffer if you interrupt Gemini mid-sentence
            if response.server_content and response.server_content.interrupted:
                while not audio_in_queue.empty():
                    audio_in_queue.get_nowait()


async def play_audio():
    """Plays 24kHz PCM audio responses through your speakers."""
    stream = await asyncio.to_thread(
        pya.open,
        format=FORMAT,
        channels=CHANNELS,
        rate=RECEIVE_SAMPLE_RATE,
        output=True,
    )
    while True:
        bytestream = await audio_in_queue.get()
        await asyncio.to_thread(stream.write, bytestream)


async def main():
    config = types.LiveConnectConfig(
        response_modalities=["AUDIO"],
        enable_affective_dialog=True,
        system_instruction=(
            "You are a concise, encouraging coding tutor watching the user's screen. "
            "Help them debug and learn without giving away full solutions unless asked."
        ),
    )
    async with client.aio.live.connect(model=MODEL_ID, config=config) as session:
        print("Connected! Speak into your mic and open your code in VS Code.")
        async with asyncio.TaskGroup() as tg:
            tg.create_task(listen_mic())
            tg.create_task(capture_screen())
            tg.create_task(send_realtime(session))
            tg.create_task(receive_from_gemini(session))
            tg.create_task(play_audio())


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Session ended.")
    except Exception:
        traceback.print_exc()
    finally:
        pya.terminate()
