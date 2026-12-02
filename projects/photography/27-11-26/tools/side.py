"""side.py ref new out y0 y1 [scale] : ref (left) | new (right)"""
import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
a = Image.open(sys.argv[1]).convert('RGB'); b = Image.open(sys.argv[2]).convert('RGB')
y0, y1 = int(sys.argv[4]), int(sys.argv[5]); s = float(sys.argv[6]) if len(sys.argv) > 6 else 0.5
w = a.width; c = Image.new('RGB', (w * 2 + 20, y1 - y0), (255, 0, 90))
c.paste(a.crop((0, y0, w, y1)), (0, 0)); c.paste(b.crop((0, y0, min(w, b.width), y1)), (w + 20, 0))
c = c.resize((int(c.width * s), int(c.height * s))); c.save(sys.argv[3], quality=78); print(sys.argv[3], c.size)
