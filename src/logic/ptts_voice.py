import ptts
from pathlib import Path
import asyncio

BASE_DIR = Path(__file__).resolve().parents[1]

async def txt_voice(text: str) -> Path:

    model_en = "hf://gradium/phonon-31m-en"
    # model_es = "hf://gradium/phonon-40m-es"


    voices_fem = ["Zoey", "Juniper", "Everly", "Harper", "Hadley", "Delia"]

    voices_man = ["Easton", "Micah", "Trevor", "Russell", "Preston", "Miles"]

    voces_uk_femeninas: list[str] = [
        "Maeve",
        "Freya",
        "Pippa",
        "Elodie-Rose",
        "Imogen",
        "Lottie",
        "Bryony",
    ]

    voces_uk_masculinas: list[str] = [
        "Alfie",
        "Hugh",
        "Edwin",
        "Spencer",
        "Toby",
        "Teddy",
    ]

    voces_personajes: list[str] = [
        "Captain Silas Blackwater",
        "Morwenna of the Deep",
        "Old Mortlake",
        "Azgorath",
        "Fennick the Young Elf",
        "The Thing Under the Stairs",
        "Vyrmathrax the Ancient",
        "Grub the Ogre",
        "Master Aldric",
        "The Snow Queen",
        "Sir Bramwell",
        "Fairy Godmother",
    ]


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
        voice=voices_man[5]
    )


    return  path


