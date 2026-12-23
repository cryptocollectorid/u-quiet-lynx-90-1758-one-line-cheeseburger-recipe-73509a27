import os
from pathlib import Path

TEXT = 'Toast a soft bun; sear a 45g thin beef patty with salt+pepper, melt American cheese on it; add ketchup, mustard, diced onion, 2 pickles; crown, wrap 1 min.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
