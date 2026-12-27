"""Entry program: copy the bundled 1024x1024 image to /output/entry.png.

Falls back to ./output/entry.png when /output cannot be created or written.
"""

import os
import shutil


def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    try:
        os.makedirs("/output", exist_ok=True)
        dst = "/output/entry.png"
        shutil.copyfile(src, dst)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        dst = "./output/entry.png"
        shutil.copyfile(src, dst)
    print(f"Wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
