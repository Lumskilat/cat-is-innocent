"""Write the entry image: a perfectly innocent cat wearing the evidence.

The cat sits calmly with its paws together and eyes closed, wearing the
goldfish bowl like an astronaut helmet, the goldfish swimming in front
of its nose, wet pawprints on the floor beside it. No caption and no
text: the helmet is the whole clue, readable at thumbnail size.

The artwork ships beside this program as entry.png (1024x1024); main()
copies it, byte for byte, to where the harness expects it.
"""

import os
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def output_path() -> Path:
    """Return where the harness expects the image."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.png"
    return Path("/output/entry.png")


def main() -> None:
    image = SOURCE.read_bytes()
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(image)
    except OSError:
        fallback = Path("./out/entry.png")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_bytes(image)
        target = fallback
    print(f"wrote {target} ({len(image)} bytes)")


if __name__ == "__main__":
    main()
