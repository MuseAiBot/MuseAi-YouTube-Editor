#!/usr/bin/env python3
"""Live-chat overlay generator for the Nov 29 episode redo.
Adapted from gen_chat_v5.py (factcheck-test): same STEP motion, same
middle-band placement, parameterized per episode instead of hardcoded
to the Gym Karen clip.

Placement (v2, Git-FED 2026-11-30 17:45 EST): chat closer to the top and
double the length. Header top y=326, chat window y=412..880 (468px tall,
double the v1 234px), newest message bottom at y=868, ~70px clear of
subtitles at y~950. Bottom unchanged from v1; the extra length goes up.
Motion (Kai Cenat study): F(t) is a STEP function. Chat sits COMPLETELY
STILL between arrivals, then the whole stack jumps up in ONE frame by
exactly (new block height + 12px gap). New messages appear at the bottom
FULLY FORMED in the same frame as the jump. No glide, no fade, no slide.

Usage: gen_chat_ep.py <script.json> <base.mp4> <duration_s> <out.mp4> <workdir>
  script.json: list of {"user","role","t","text","preseed"} in MAIN LOCAL
    time (0 = start of the episode main content). Pre-seed t < 0.
  base.mp4: the episode main video (GIF/subs/sounds already baked in).
  out.mp4: main video with chat + header overlaid, audio stream-copied.
  workdir: where strip/header PNGs and sample crops are written.
"""
import json
import os
import subprocess
import sys
from bisect import bisect_right

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SCRIPT, BASE, DUR, OUT, WD = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4], sys.argv[5]
FACT = os.path.dirname(SCRIPT)

CHAT_W = 384
CHAT_X = 1536
BAND_TOP = 164
HEADER_H = 86
WIN_TOP = BAND_TOP + HEADER_H  # 250
WIN_BOT = 718
WIN_H = WIN_BOT - WIN_TOP  # 468, double the v1 234
BOTTOM_Y = 706
MARGIN = 10
TEXT_W = CHAT_W - 2 * MARGIN  # 364
GAP = 12
FPS = 30
STRIP_TOP_MARGIN = 300
STRIP_BOT_MARGIN = 300

FONT_TEXT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
f_user = ImageFont.truetype(FONT_BOLD, 20)
f_msg = ImageFont.truetype(FONT_TEXT, 19)
f_emoji128 = ImageFont.truetype(FONT_EMOJI, 109)
f_head = ImageFont.truetype(FONT_BOLD, 23)
f_sub = ImageFont.truetype(FONT_TEXT, 15)
EMOJI_H = 22

users = json.load(open(f"{FACT}/usernames.json"))
by_name = {u["name"]: u for u in users}
script = json.load(open(SCRIPT))
for m in script:
    assert m["user"] in by_name, m["user"]
    assert by_name[m["user"]]["role"] == m["role"], (m["user"], m["role"])


def hex2rgb(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def stroke_text(draw, xy, s, font, fill):
    x, y = xy
    draw.text((x + 2, y + 2), s, font=font, fill=(0, 0, 0, 255),
              stroke_width=2, stroke_fill=(0, 0, 0, 255))
    draw.text((x, y), s, font=font, fill=fill,
              stroke_width=2, stroke_fill=(0, 0, 0, 255))


BADGE = {"mod": ("MOD", (70, 230, 150)), "bot": ("BOT", (180, 150, 255)),
         "admin": ("ADMIN", (255, 100, 100)), "regular": (None, None)}


def is_emoji(ch):
    o = ord(ch)
    return (0x1F000 <= o <= 0x1FAFF or 0x2600 <= o <= 0x27BF
            or o in (0xFE0F, 0x200D, 0x2764))


def emoji_image(token, height=EMOJI_H):
    tmp = Image.new("RGBA", (140 * len(token), 140), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    d.text((4, 4), token, font=f_emoji128, embedded_color=True)
    bbox = tmp.getbbox()
    if bbox is None:
        return None
    crop = tmp.crop(bbox)
    w = int(crop.width * height / crop.height)
    return crop.resize((max(w, 1), height), Image.LANCZOS)


def token_width(draw, w, emo):
    if emo:
        return EMOJI_H * sum(1 for c in w if is_emoji(c))
    return draw.textlength(w, font=f_msg)


def wrap_tokens(draw, text, max_w):
    words = text.split(" ")
    lines, cur, cur_w = [], [], 0
    for w in words:
        emo = len(w) > 0 and all(is_emoji(c) for c in w)
        ww = token_width(draw, w, emo)
        add = ww + (draw.textlength(" ", font=f_msg) if cur else 0)
        if cur and cur_w + add > max_w:
            lines.append(cur)
            cur, cur_w = [(w, emo)], ww
        else:
            cur.append((w, emo))
            cur_w += add
    if cur:
        lines.append(cur)
    return lines


probe = Image.new("RGBA", (10, 10), (0, 0, 0, 0))
pd = ImageDraw.Draw(probe)
heights, nlines = [], []
for m in script:
    lines = wrap_tokens(pd, m["text"], TEXT_W)
    nlines.append(len(lines))
    heights.append(26 + 24 * len(lines))
    assert len(lines) <= 4, (m["user"], m["text"], len(lines))

times = [m["t"] for m in script]
spacings = [heights[k] + GAP for k in range(len(script) - 1)]
R = [0]
for sp in spacings:
    R.append(R[-1] + sp)
R = [int(round(r)) for r in R]
print(f"blocks: min h {min(heights)} max h {max(heights)} "
      f"total strip content height: {R[-1] + heights[-1]} px "
      f"for {len(script)} messages", flush=True)


def latest_k(t):
    return bisect_right(times, t) - 1


def F(t):
    k = latest_k(t)
    return R[k] + heights[k] - (BOTTOM_Y - BAND_TOP - HEADER_H)


def crop_top(t):
    return int(round(STRIP_TOP_MARGIN + F(t)))


def msg_screen_y(k, t):
    return (BAND_TOP + HEADER_H) + (STRIP_TOP_MARGIN + R[k]) - crop_top(t)


# asserts: arrival fully visible (bottom at BOTTOM_Y), constant between arrivals
for k in range(len(script)):
    y = msg_screen_y(k, times[k])
    assert abs((y + heights[k]) - BOTTOM_Y) < 1.5, (k, y)
for k in range(len(script) - 1):
    jump = F(times[k + 1]) - F(times[k])
    assert jump == heights[k + 1] + GAP, (k, jump)
    for frac in (0.1, 0.5, 0.9):
        t_mid = times[k] + frac * (times[k + 1] - times[k])
        assert F(t_mid) == F(times[k]), (k, t_mid)
print(f"step check OK: every message bottom hits y={BOTTOM_Y} at arrival, "
      "F constant between arrivals, jump = new block h + 12", flush=True)

STRIP_H = STRIP_TOP_MARGIN + R[-1] + heights[-1] + STRIP_BOT_MARGIN
strip = Image.new("RGBA", (CHAT_W, STRIP_H), (0, 0, 0, 0))
d = ImageDraw.Draw(strip)
for k, m in enumerate(script):
    user = by_name[m["user"]]
    x = MARGIN
    y = STRIP_TOP_MARGIN + R[k]
    badge, bcolor = BADGE[user["role"]]
    bx = x
    if badge:
        stroke_text(d, (bx, y), badge, f_user, bcolor + (255,))
        bx += d.textlength(badge, font=f_user) + 7
    stroke_text(d, (bx, y), user["name"], f_user, hex2rgb(user["color"]) + (255,))
    ty = y + 26
    for line in wrap_tokens(d, m["text"], TEXT_W):
        lx = x
        for word, emo in line:
            if emo:
                im = emoji_image(word)
                if im is not None:
                    strip.paste(im, (int(lx), int(ty) + 1), im)
                    lx += im.width + d.textlength(" ", font=f_msg)
            else:
                stroke_text(d, (lx, ty), word, f_msg, (255, 255, 255, 255))
                lx += d.textlength(word, font=f_msg) + d.textlength(" ", font=f_msg)
        ty += 24
strip.save(f"{WD}/chat-strip.png")

hdr = Image.new("RGBA", (CHAT_W, HEADER_H), (0, 0, 0, 0))
hd = ImageDraw.Draw(hdr)
hd.ellipse([24, 26, 40, 42], fill=(235, 40, 40, 255))
stroke_text(hd, (48, 20), "LIVE CHAT", f_head, (255, 255, 255, 255))
stroke_text(hd, (24, 48), "every claim gets checked", f_sub, (200, 200, 200, 255))
hdr.save(f"{WD}/chat-header.png")

arr = np.asarray(strip)
for name, t in [("chat-t0", 0.2), ("chat-t5", 5.0), ("chat-t40", 40.0),
                ("chat-t80", 80.0), ("chat-t115", 115.0)]:
    if t < DUR:
        c0 = crop_top(t)
        Image.fromarray(arr[c0:c0 + WIN_H, :, :]).save(f"{WD}/{name}.png")

n_frames = int(DUR * FPS)
cmd = ["ffmpeg", "-y",
       "-i", BASE,
       "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{CHAT_W}x{WIN_H}",
       "-r", str(FPS), "-i", "pipe:0",
       "-i", f"{WD}/chat-header.png",
       "-filter_complex",
       f"[0:v][1:v]overlay=1536:{WIN_TOP}[bg];[bg][2:v]overlay=1536:{BAND_TOP}[v]",
       "-map", "[v]", "-map", "0:a",
       "-c:v", "libx264", "-crf", "18", "-preset", "medium",
       "-c:a", "copy", "-t", str(DUR), OUT]
print("composing chat overlay ...", flush=True)
p = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
for n in range(n_frames):
    t = n / FPS
    c0 = crop_top(t)
    frame = arr[c0:c0 + WIN_H, :, :]
    try:
        p.stdin.write(frame.tobytes())
    except BrokenPipeError:
        break
p.stdin.close()
out = p.stdout.read().decode(errors="replace")
if p.wait() != 0:
    print(out[-3000:])
    sys.exit(f"ffmpeg failed (exit {p.returncode})")
print("chat overlay done", flush=True)
print("\n".join(out.splitlines()[-4:]))
