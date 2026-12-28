"""Select an installed font without bundling font files."""
import os
from functools import lru_cache
from PIL import ImageFont


@lru_cache(maxsize=64)
def font(size):
    for path in (os.getenv("OPENMOTION_FONT"), "arialbd.ttf",
                 "DejaVuSans-Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"):
        if path:
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                pass
    return ImageFont.load_default(size=size)
