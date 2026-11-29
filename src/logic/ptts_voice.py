import ptts
from pathlib import Path
import asyncio

BASE_DIR = Path(__file__).resolve().parents[1]





async def txt_voice(text: str, voice: str="Micah") -> Path:

    model_en = "hf://gradium/phonon-31m-en"
    # model_es = "hf://gradium/phonon-40m-es"



    tss = ptts.TTS(
        model_en,
        lang="en",
        quant="q8"
    )

    path = BASE_DIR / "assets" / "voice" / "audio.wav"
    path.parent.mkdir(parents=True, exist_ok=True)

    await asyncio.to_thread(
        tss.save,
        str(path),
        text,
        voice=voice
    )


    return  path


