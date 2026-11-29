from pathlib import Path
import subprocess
import platform
import asyncio

async def handle_sound_sys(path: Path):
    match platform.system():
        case "Windows":
            import winsound
            
            await asyncio.to_thread(
                winsound.PlaySound, # type: ignore
                str(path),
                winsound.SND_FILENAME # type: ignore
            )
        case "linux":
            
            subprocess.run(["pw-play", str(path)], check=True)
        case _:
            raise NotImplementedError(
                "Unsupported operating system"
            )