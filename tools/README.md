# Cozy colouring video toolkit

1080x1920 "speed colouring" video: a room with a real window (snow falling outside, fairy lights),
candles on the sill, and a page on a wooden table that a marker colours in. Soft lofi soundtrack.

    pip install --break-system-packages cairocffi
    cd tools
    python3 render.py <motif> stills 10 25 43   # look at stills first
    python3 render.py <motif> video             # -> video.mp4 + pen_log.json
    python3 audio.py [--no-music]               # -> audio.wav (uses pen_log.json)
    ffmpeg -i video.mp4 -i audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

Files: helpers.py (page placement, shapes, marker), room.py (window room background, snow, candles),
render.py (colouring animation), audio.py (music + fire crackle + marker sound), motifs/*.py.

## New motif
Copy motifs/reading_nook.py. Page coordinates are 840x1100, drawing area 40..800 x 40..1060.
REGIONS is in painter order (later regions cover earlier ones): (name, path_fn, colour, shade colour|None, detail_fn|None).
ORDER is the colouring order (every region once). SHADE maps region -> ((dx,dy) shaded side, fraction).
Optional: page_snow_clip (path fn where animated snow falls inside the drawing), PAGE_SNOW_AFTER,
PAGE_GLOW (x,y) + PAGE_GLOW_AFTER (a lamp/candle glow that switches on when that region is coloured).
Rules: original drawings only (never copy motifs from published colouring books, brands or known characters);
cozy warm palette; check stills for gaps, stray lines and overlaps before rendering the video.

## Done motifs (don't repeat soon)
- winter_window (posted 2026-12-26)
- reading_nook (2026-12-26 evening)
- fireplace_stockings (2026-12-27, slot 1)
- cookie_baking (2026-12-27, slot 2)
- snowy_cabin (2026-12-27, slot 3)
