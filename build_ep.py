#!/usr/bin/env python3
"""Build ONE Nov 30 podcast episode (YouFlow 1, merged flow), parameterized.
Usage: build_ep.py <config.json>  (resumable per step)
Config keys: ep (int), title, slug, ep_start, ep_end,
  dolphins: [{word, mute_start, mute_end, word_start, word_end}] (source s),
  bonks: [source s], spoken_summary, card_summary, chat_messages (path).
Silence: all padded spans (start+0.10 to end-0.10) inside range.
"""
import json, os, re, subprocess, sys, textwrap, hashlib
from PIL import Image, ImageDraw, ImageFont

BASE = "/home/hatch/workspace/video-editor"
W30 = f"{BASE}/work/2026-11-30"
OUT30 = f"{BASE}/output/2026-11-30"
SRC = f"{W30}/2026-11-30-18-54-38.mp4"
SFX = f"{BASE}/sfx-his-only"
GIF = "/home/hatch/workspace/user/media_library/image/subsribe-youtube.gif"
TTS_CARD = f"{BASE}/sfx-test/tts-card-loud-stereo.mp4"   # 2.507s, loud stereo
AD = f"{BASE}/work/2026-11-25/youflow1/ad-muse-ai-social-1080p30-stereo.mp4"  # 10.026s
TTS_VENV_PY = "/tmp/tts-venv/bin/python"
CARD_SECS = 12.75
CFG = json.load(open(sys.argv[1]))
EP_NUM = CFG["ep"]
AD_FILE = CFG.get("ad_file", AD)
FADE_OUT_S = CFG.get("fade_out_s", 5)
EP_START, EP_END = CFG["ep_start"], CFG["ep_end"]
TITLE = CFG["title"]
SLUG = CFG["slug"]
SPOKEN_SUMMARY = CFG["spoken_summary"]
CARD_SUMMARY = CFG["card_summary"]
DOLPHINS_SRC = CFG.get("dolphins", [])
BONKS_SRC = CFG.get("bonks", [])
CHAT_MSG_PATH = CFG["chat_messages"]
WORDS_PATH = CFG.get("words_file", f"{W30}/transcript-words.json")
MOD_CUTS = CFG.get("mod_cuts", [])
VOL = {"dolphin-censor.mp3": 0.5, "bonk-making-fun.mp3": 0.5,
       "subscribe-chime.mp3": 0.5, "fast-whoosh-intro.mp3": 0.4}

POP = "{\\fscx80\\fscy80\\t(0,120,\\fscx110\\fscy110)\\t(120,300,\\fscx100\\fscy100)}"
ASS_HEAD = """[Script Info]
Title: YouFlow 1 - ep01 github-shadowban-journey
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: PopBold,DejaVu Sans,64,&H00FFFFFF,&H0000FFFF,&H00000000,&HFF000000,1,0,0,0,100,100,0,0,1,4,2,2,40,40,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def run(cmd, tag):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"!! {tag} FAILED rc={r.returncode}\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}", flush=True)
        raise SystemExit(1)
    return r

def probe(path):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", path], capture_output=True, text=True)
        return float(r.stdout.strip())
    except Exception:
        return -1.0

def ass_time(t):
    return f"{int(t//3600)}:{int((t%3600)//60):02d}:{t%60:05.2f}"

def esc(t):
    return t.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}")

def build_ass(words, path, censor=None):
    censor = censor or set()
    def disp(w):
        core = re.sub(r"^[^A-Za-z]+|[^A-Za-z]+$", "", w).lower()
        return " [censored]" if core in censor else w
    lines = [ASS_HEAD]
    for gi in range(0, len(words), 4):
        phrase = words[gi:gi + 4]
        for k, w in enumerate(phrase):
            start = w["start"]
            end = w["end"] if w["end"] > w["start"] else w["start"] + 0.08
            segs = []
            for pw in phrase[:k]:
                segs.append("{\\c&HFFFFFF&}" + esc(disp(pw["word"])) + " ")
            segs.append("{\\c&H00FFFF&}" + esc(disp(w["word"])))
            lines.append(f"Dialogue: 0,{ass_time(start)},{ass_time(end)},PopBold,,0,0,0,,{POP}{''.join(segs)}")
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    return len(lines) - 9

def render_card(title, summary, png_path):
    W, H = 1920, 1080
    img = Image.new("RGB", (W, H), (10, 10, 14))
    dr = ImageDraw.Draw(img)
    dr.rectangle([80, 80, W-80, H-80], outline=(212, 175, 55), width=4)
    f_head = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72)
    f_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 54)
    f_body = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 46)
    f_foot = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 36)
    dr.text((W//2, 190), "AI SUMMARY", font=f_head, fill=(212, 175, 55), anchor="mm")
    dr.text((W//2, 300), title, font=f_title, fill=(255, 255, 255), anchor="mm")
    dr.line([(300, 360), (W-300, 360)], fill=(120, 120, 120), width=2)
    lines = []
    for para in summary.split("\n"):
        lines += textwrap.wrap(para, width=52)
    y = 430
    for ln in lines:
        dr.text((W//2, y), ln, font=f_body, fill=(235, 235, 235), anchor="mm")
        y += 68
    dr.text((W//2, H-160), "Muse AI", font=f_foot, fill=(160, 160, 160), anchor="mm")
    img.save(png_path)

def main():
    wd = os.path.join(W30, f"ep{EP_NUM:02d}")
    os.makedirs(wd, exist_ok=True)
    os.makedirs(OUT30, exist_ok=True)

    # --- cuts: padded silence spans inside episode range ---
    spans = []
    for line in open(f"{W30}/silence-spans.txt"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line.split("|")[0].split()
        spans.append((float(p[0]), float(p[1])))
    cuts = []
    for s, e in spans:
        cs, ce = max(s + 0.10, EP_START), min(e - 0.10, EP_END)
        if ce - cs >= 0.20:
            cuts.append([round(cs, 3), round(ce, 3)])
    for ms, me in MOD_CUTS:
        cs, ce = max(ms, EP_START), min(me, EP_END)
        if ce - cs >= 0.20:
            cuts.append([round(cs, 3), round(ce, 3)])
    cuts.sort()
    removed = sum(b - a for a, b in cuts)
    main_dur = (EP_END - EP_START) - removed
    print(f"cuts: {len(cuts)} spans, {removed:.2f}s removed, main {main_dur:.2f}s", flush=True)

    def remap(t):
        return t - sum(min(e, t) - s for s, e in cuts if s < t) - EP_START

    # kept segments
    kept, cur = [], EP_START
    for (s, e) in cuts:
        if s > cur:
            kept.append((cur, s))
        cur = max(cur, e)
    if cur < EP_END:
        kept.append((cur, EP_END))
    assert abs(sum(e - s for s, e in kept) - main_dur) < 0.01
    print(f"kept {len(kept)} segments", flush=True)

    # --- remapped words ---
    # Root-cause guard (ep04, 2026-12-01): faster-whisper tiny hallucinates
    # stray words (e.g. "You") during long silence spans. Those words sit
    # INSIDE a cut span, remap to the cut-start time with zero duration, and
    # used to render as phantom subtitles. Only words starting inside a KEPT
    # segment are real speech; drop the rest.
    words_all = json.load(open(WORDS_PATH))["words"]
    words = []
    n_dropped_cut = 0
    for w in words_all:
        if EP_START <= w["start"] < EP_END:
            if not any(s <= w["start"] < e for s, e in kept):
                n_dropped_cut += 1
                continue
            words.append({"word": w["word"], "start": round(remap(w["start"]), 3),
                          "end": round(remap(w["end"]), 3)})
    print(f"words in episode: {len(words)} (dropped {n_dropped_cut} hallucinated in-cut)", flush=True)

    # --- dolphins + bonks in main-local time ---
    dolphins = [{"word": d["word"],
                 "mute_start": round(remap(d["mute_start"]), 3),
                 "mute_end": round(remap(d["mute_end"]), 3),
                 "word_start": round(remap(d["word_start"]), 3)}
                for d in DOLPHINS_SRC]
    bonk_ts = [round(remap(b), 3) for b in BONKS_SRC]
    print(f"dolphins {dolphins}, bonks {bonk_ts}", flush=True)

    spec = {"title": TITLE, "slug": SLUG, "ep": EP_NUM, "ep_start": EP_START, "ep_end": EP_END,
            "cuts": cuts, "removed_s": round(removed, 2), "main_duration": round(main_dur, 3),
            "kept_segments": kept, "words": words, "dolphins": dolphins,
            "bonk_ts": bonk_ts, "spoken_summary": SPOKEN_SUMMARY,
            "card_summary": CARD_SUMMARY}
    json.dump(spec, open(os.path.join(wd, "spec.json"), "w"), indent=1)

    # --- ASS subtitles ---
    # Censor the Dolphin-covered words in the rendered text too (audio was
    # already muted + Dolphin; the raw word must not stay readable).
    censor = {d["word"].strip().lower() for d in DOLPHINS_SRC}
    ass = os.path.join(wd, f"ep{EP_NUM:02d}-subs.ass")
    nev = build_ass(words, ass, censor)
    print(f"ASS {nev} events (censor set: {sorted(censor)})", flush=True)

    # --- summary TTS via edge-tts (ChristopherNeural, proxy) ---
    tts_mp3 = os.path.join(wd, "summary-tts.mp3")
    tts48 = os.path.join(wd, "summary-tts-48k.wav")
    if not os.path.exists(tts48):
        if not os.path.exists(tts_mp3):
            code = (
                "import asyncio, edge_tts\n"
                "async def main():\n"
                f"    c = edge_tts.Communicate({SPOKEN_SUMMARY!r}, voice='en-US-ChristopherNeural', proxy='http://127.0.0.1:3129')\n"
                f"    await c.save({tts_mp3!r})\n"
                "asyncio.run(main())\n")
            run([TTS_VENV_PY, "-c", code], "edge-tts summary")
        tmp = tts48 + ".tmp.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", tts_mp3, "-af",
             "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000", "-ar", "48000", "-ac", "2", tmp],
            "loudnorm summary TTS")
        d = probe(tmp)
        # card is 12.75s, TTS starts at 0.5s -> must fit in 12.25s
        if d > 12.25:
            factor = min(d / 12.25, 1.3)
            run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af",
                 f"atempo={factor:.3f}", tts48], "atempo summary TTS")
            print(f"  summary TTS {d:.1f}s -> atempo {factor:.2f} -> {probe(tts48):.1f}s", flush=True)
        else:
            os.replace(tmp, tts48)
            print(f"  summary TTS {d:.1f}s (fits 12.25s window)", flush=True)

    # --- summary card 12.75s ---
    png = os.path.join(wd, "card.png")
    render_card(TITLE, CARD_SUMMARY, png)
    card = os.path.join(wd, "card.mp4")
    if not (os.path.exists(card) and abs(probe(card) - CARD_SECS) < 0.1):
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", png, "-i", tts48,
             "-filter_complex", "[1:a]adelay=500:all=1,apad,atrim=0:12.75[a]",
             "-map", "0:v", "-map", "[a]", "-t", str(CARD_SECS),
             "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
             "-r", "30", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
             "-movflags", "+faststart", card], "card encode")
    print(f"  card {probe(card):.2f}s", flush=True)

    # --- normalize TTS card to 48k stereo ---
    tts48mp4 = os.path.join(wd, "tts-card-48k.mp4")
    if not (os.path.exists(tts48mp4) and abs(probe(tts48mp4) - 2.507) < 0.1):
        run(["ffmpeg", "-y", "-v", "error", "-i", TTS_CARD, "-c:v", "copy",
             "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
             "-movflags", "+faststart", tts48mp4], "normalize TTS card")

    # --- main build: kept segments + GIF + subs + sounds ---
    # Single-input trim filtergraph (NOT -ss/-t per input): per-input seeks
    # ceil each segment to a whole frame, +~12ms x 82 segments = +1.02s
    # drift in the first attempt. trim/atrim on one decode stays sample/frame
    # accurate with no systematic bias.
    main = os.path.join(wd, "main.mp4")
    if not (os.path.exists(main) and abs(probe(main) - main_dur) < 0.5):
        fc, inputs = [], ["-i", SRC]
        for i, (s, e) in enumerate(kept):
            fc.append(f"[0:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS[v{i}]")
            fc.append(f"[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS[a{i}]")
        vcat = "".join(f"[v{i}]" for i in range(len(kept)))
        acat = "".join(f"[a{i}]" for i in range(len(kept)))
        fc.append(f"{vcat}concat=n={len(kept)}:v=1:a=0[vcat]")
        fc.append(f"{acat}concat=n={len(kept)}:v=0:a=1[acat]")
        gif_idx = 1
        inputs += ["-ignore_loop", "0", "-i", GIF]
        fc.append(f"[{gif_idx}:v]scale=600:-2,format=rgba[gifsc]")
        fc.append(f"[vcat][gifsc]overlay=(W-w)/2:(H-h)/2:enable='between(t,0,4.35)':eof_action=pass[vov]")
        fc.append(f"[vov]subtitles='{ass}'[vout]")
        chain = ["[acat]aresample=48000"]
        for d in dolphins:
            chain.append(f"volume=0:enable='between(t,{d['mute_start']:.3f},{d['mute_end']:.3f})'")
        fc.append(",".join(chain) + "[base]")
        fx = []
        idx = 2
        for d in dolphins:
            inputs += ["-i", f"{SFX}/dolphin-censor.mp3"]
            fc.append(f"[{idx}:a]aresample=48000,volume=0.5,adelay={int(round(d['mute_start']*1000))}:all=1[d{idx}]")
            fx.append(f"[d{idx}]"); idx += 1
        for bt in bonk_ts:
            inputs += ["-i", f"{SFX}/bonk-making-fun.mp3"]
            fc.append(f"[{idx}:a]aresample=48000,volume=0.5,adelay={int(round(bt*1000))}:all=1[d{idx}]")
            fx.append(f"[d{idx}]"); idx += 1
        # chime + whoosh intro at 0.0 (as ordered: chime with GIF, whoosh intro)
        for f in ("subscribe-chime.mp3", "fast-whoosh-intro.mp3"):
            inputs += ["-i", f"{SFX}/{f}"]
            fc.append(f"[{idx}:a]aresample=48000,volume={VOL[f]},adelay=0:all=1[d{idx}]")
            fx.append(f"[d{idx}]"); idx += 1
        # whoosh outro at main_dur - 3.155918
        inputs += ["-i", f"{SFX}/fast-whoosh-intro.mp3"]
        fc.append(f"[{idx}:a]aresample=48000,volume=0.4,adelay={int(round((main_dur-3.155918)*1000))}:all=1[d{idx}]")
        fx.append(f"[d{idx}]"); idx += 1
        n_in = 1 + len(fx)
        aout_chain = f"[base]{''.join(fx)}amix=inputs={n_in}:normalize=0,atrim=0:{main_dur:.3f}"
        if FADE_OUT_S > 0:
            aout_chain += f",afade=t=out:st={main_dur-FADE_OUT_S:.3f}:d={FADE_OUT_S}"
        fc.append(aout_chain + "[aout]")
        cmd = (["ffmpeg", "-y", "-v", "error", "-threads", "4"] + inputs +
               ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
                "-movflags", "+faststart", main])
        run(cmd, "main build")
        d = probe(main)
        print(f"  main {d:.2f}s (expected {main_dur:.2f}s)", flush=True)
        assert abs(d - main_dur) < 0.5, "main duration mismatch"

    # --- live chat overlay (adapted v3 generator, header y=164, transparent) ---
    chatdir = os.path.join(wd, "chat")
    os.makedirs(chatdir, exist_ok=True)
    # usernames.json for the generator: {name, role, color}
    roster = json.load(open(f"{W30}/chat-usernames-ep01.json"))
    palette = ["#FF6B6B", "#FF9F43", "#FECA57", "#1DD1A1", "#48DBFB", "#A29BFE",
               "#FD79A8", "#00D2D3", "#F368E0", "#FF9F43", "#54A0FF", "#5F27CD",
               "#10AC84", "#EE5253", "#0ABDE3", "#FECA57"]
    users = []
    role_map = {"moderators": "mod", "bots": "bot", "admin": "admin", "regular": "regular"}
    for group, names in roster.items():
        for j, nm in enumerate(names):
            h = int(hashlib.md5(nm.encode()).hexdigest()[:6], 16)
            users.append({"name": nm, "role": role_map[group], "color": palette[h % len(palette)]})
    json.dump(users, open(os.path.join(chatdir, "usernames.json"), "w"), indent=1)
    # chat script: remapped times; first 10 (source 0.0-1.8s) preseeded
    msgs = json.load(open(CHAT_MSG_PATH))["messages"]
    script = []
    for i, m in enumerate(msgs):
        t = remap(m["t"])
        if i < 10:
            t = t - 2.0  # preseed: panel full from first frame
        script.append({"user": m["user"],
                       "role": "mod" if m["role"] == "moderator" else m["role"],
                       "t": round(t, 3), "text": m["text"],
                       **({"preseed": True} if i < 10 else {})})
    # The generator's step function needs STRICTLY increasing times
    # (bisect_right picks the LAST message at a duplicated time, breaking the
    # arrival assert). Bursts of messages generated at one source second
    # collapse to one remapped time after silence removal; nudge each to
    # prev+0.04s (just over one frame), preserving order.
    prev = None
    nudged = 0
    for m in script:
        if prev is not None and m["t"] <= prev:
            m["t"] = round(prev + 0.04, 3)
            nudged += 1
        prev = m["t"]
    print(f"  chat times nudged for strict increase: {nudged}", flush=True)
    json.dump(script, open(os.path.join(chatdir, f"chat-script-ep{EP_NUM:02d}.json"), "w"), indent=1)
    print(f"  chat script: {len(script)} msgs, preseed 10, last t {script[-1]['t']:.2f}s", flush=True)

    main_chat = os.path.join(wd, "main-chat.mp4")
    if not (os.path.exists(main_chat) and abs(probe(main_chat) - main_dur) < 1.0):
        run([sys.executable, os.path.join(W30, "gen_chat_ep01.py"),
             os.path.join(chatdir, f"chat-script-ep{EP_NUM:02d}.json"), main, f"{main_dur:.3f}",
             main_chat, chatdir], "live-chat overlay")
        d = probe(main_chat)
        print(f"  main-chat {d:.2f}s (expected {main_dur:.2f}s)", flush=True)
        assert abs(d - main_dur) < 1.0, "main-chat duration mismatch"

    # --- final concat: main-chat + card + TTS card + ad ---
    final = os.path.join(OUT30, f"2026-11-30-ep{EP_NUM:02d}-{SLUG}.mp4")
    ad_dur = probe(AD_FILE)
    expected = main_dur + CARD_SECS + 2.507 + ad_dur
    if not (os.path.exists(final) and abs(probe(final) - expected) < 1.0):
        lst = os.path.join(wd, "concat.txt")
        with open(lst, "w") as f:
            for p in (main_chat, card, tts48mp4, AD_FILE):
                f.write(f"file '{p}'\n")
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
             "-i", lst, "-c", "copy", "-movflags", "+faststart", final], "final concat")
    d = probe(final)
    print(f"FINAL {final} {d:.2f}s (expected {expected:.2f}s) {os.path.getsize(final)} B", flush=True)
    assert abs(d - expected) < 1.0, "final duration mismatch"
    json.dump({"file": final, "duration": d, "expected": expected,
               "size": os.path.getsize(final), "main_duration": main_dur,
               "n_cuts": len(cuts), "removed_s": round(removed, 2),
               "n_words": len(words), "dolphins": dolphins, "bonk_ts": bonk_ts,
               "n_chat": len(script)},
              open(os.path.join(wd, "build-result.json"), "w"), indent=1)
    print("=== BUILD OK ===", flush=True)

if __name__ == "__main__":
    main()
