# Cozy colouring video toolkit

Builds a 1080x1920 "speed colouring" video of an original line drawing on a wooden table,
with candle light, falling snow in the window and a soft lofi soundtrack.

    pip install --break-system-packages cairocffi
    cd tools
    python3 render.py stills 12 40   # check stills first
    python3 render.py video          # -> video.mp4 + pen_log.json
    python3 audio.py                 # -> audio.wav (uses pen_log.json)
    ffmpeg -i video.mp4 -i audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

A new motif = new REGIONS / ORDER / SHADE in scene.py (painter order, page coords 840x1100).
Keep: a window with falling snow or a visible candle, warm cozy palette, original drawings only
(never copy motifs from published colouring books or known characters).
