#!/usr/bin/env python3
"""Generate live-chat messages for a Nov 30 episode from its transcript.
Usage: gen_chat.py <ep_start> <ep_end> <out_json> [seed]
Output: {"episode_range": [start, end], "messages": [{"t","user","role","text"}]}
Times are ABSOLUTE source seconds (build_ep.py remaps them through the
silence cuts; first 10 are pre-seeded so the panel is full from frame 0).
Mirrors ep01's mix: ~25% fact-check (grounded ONLY in what he says in the
segment), ~20% emoji-only, ~55% generic reactions. No invented URLs,
no invented external facts. Users/roles come from chat-usernames-ep01.json.
"""
import json, random, re, sys

W30 = "/home/hatch/workspace/video-editor/work/2026-11-30"
EP_START, EP_END = float(sys.argv[1]), float(sys.argv[2])
OUT = sys.argv[3]
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 7
WORDS_PATH = sys.argv[5] if len(sys.argv) > 5 else f"{W30}/transcript-words.json"

roster = json.load(open(f"{W30}/chat-usernames-ep01.json"))
words_data = json.load(open(WORDS_PATH))
segments = words_data["segments"]

MODS = roster["moderators"]; BOTS = roster["bots"]; ADMIN = roster["admin"]
REGS = roster["regular"]
ALL = [(n, "moderator") for n in MODS] + [(n, "bot") for n in BOTS] + \
      [(n, "admin") for n in ADMIN] + [(n, "regular") for n in REGS]

rng = random.Random(SEED)

GENERIC = [
    "LETS GOOO", "chat is LIVE \U0001f525", "W stream W stream", "this is actually so real",
    "he's not wrong tho", "LMAO", "facts", "fr fr", "he's cooking", "this part is crazy",
    "no way", "bro what", "I felt that", "same energy", "he's spitting facts",
    "audio sounds clean today \U0001f3a7", "mods are awake", "first time catching one live",
    "here before it blows up", "this is the one", "clip it", "someone clip that \U0001f4ce",
    "he said what he said", "real talk", "this aged well", "underrated take",
    "he's been grinding fr", "respect the grind", "okay this is wild", "wait what did he just say",
    "run it back", "this is gold", "he never misses", "chat going crazy rn",
    "I'm locked in", "this is my favorite part", "he's so real for this",
    "the way he just said that \U0001f480", "no cap", "big W", "this is cinema",
    "he's him", "watching this live hits different", "lets gooo", "yooo",
    "this man does not miss", "he's built different", "so true", "literally me",
    "he's talking to us fr", "this is the content I signed up for",
]
EMOJI_ONLY = ["\U0001f440\U0001f440\U0001f440", "\U0001f525\U0001f525\U0001f525",
              "\U0001f480\U0001f480\U0001f480", "\U0001f602\U0001f602\U0001f602",
              "\U0001f525", "\U0001f440", "\U0001f602", "\U0001f4af", "\U0001f64c",
              "\U0001f525\U0001f525", "\U0001f440\U0001f440", "\U0001f602\U0001f602"]
MOD_LINES = ["mod check: chat rules in the pinned, be nice",
             "keep it chill in chat", "no spam please", "mods are watching \U0001f440",
             "be nice to each other", "clip that for the highlights"]
BOT_FACT_TMPL = [
    "Fact check: he just said {q}",
    "he literally just said {q}",
    "Stat check: {q}",
    "ClipBot: {q} — someone clip that",
    "he's talking about {q} rn",
    "VibeBot: chat is locked in for {q}",
]
ADMIN_LINES = ["Muse here — he's telling it straight", "Muse: noted, chat",
               "Muse here, watching along"]

def clean_word(w):
    return re.sub(r"[^a-zA-Z0-9'\-]", "", w).strip()

def key_phrase(seg_text):
    # a short grounded quote: 4-7 words from the segment, no invention
    ws = [clean_word(w) for w in seg_text.split()]
    ws = [w for w in ws if w]
    if len(ws) < 4:
        return None
    start = rng.randrange(0, max(1, len(ws) - 4))
    phrase = " ".join(ws[start:start + rng.choice([4, 5, 6])])
    return phrase.lower()

segs = [s for s in segments if s["end"] > EP_START and s["start"] < EP_END]
segs = [s for s in segs if s["start"] >= EP_START - 1 and s["end"] <= EP_END + 1]

# main-local duration estimate: source span minus silence inside range
spans = []
for line in open(f"{W30}/silence-spans.txt"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    p = line.split("|")[0].split()
    spans.append((float(p[0]), float(p[1])))
cuts = []
for s0, e0 in spans:
    cs, ce = max(s0 + 0.10, EP_START), min(e0 - 0.10, EP_END)
    if ce - cs >= 0.20:
        cuts.append((cs, ce))
cuts.sort()
removed = sum(e - s for s, e in cuts)
main_dur = (EP_END - EP_START) - removed
# kept segments: (src_start, src_end, main_start) — for main->source mapping
kept = []
cur_src, cur_main = EP_START, 0.0
for s, e in cuts:
    if s > cur_src:
        kept.append((cur_src, s, cur_main))
        cur_main += s - cur_src
    cur_src = max(cur_src, e)
if cur_src < EP_END:
    kept.append((cur_src, EP_END, cur_main))
def src_from_main(m):
    for s0, s1, m0 in kept:
        if m0 <= m < m0 + (s1 - s0):
            return s0 + (m - m0)
    return kept[-1][1] - 0.01
# target ~1 message per 1.35s of main content
n_target = int(main_dur / 1.35)

messages = []
# --- preseed: first 10, at ep_start + 0.0..1.8 ---
preseed_texts = [
    "LETS GOOO first podcast live \U0001f440", "chat is LIVE \U0001f525",
    "here before it blows up", "first time catching one live, what did I miss",
    "audio sounds clean today \U0001f3a7", "\U0001f440\U0001f440\U0001f440",
    "W stream W stream", "mod check: chat rules in the pinned, be nice",
    "LETS GOOO", "this is gonna be good",
]
preseed_users = [("retro_rita", "regular"), ("yappy_yusuf", "regular"),
                 ("HarborLight", "moderator"), ("ModZed", "moderator"),
                 ("fuzzy_fred", "regular"), ("iris_ink", "regular"),
                 ("xray_xena", "regular"), ("FernWatcher", "moderator"),
                 ("groovy_greg", "regular"), ("sable_sam", "regular")]
for i, (u, r) in enumerate(preseed_users):
    messages.append({"t": round(EP_START + i * 0.2, 2), "user": u, "role": r,
                     "text": preseed_texts[i]})

# --- live messages on a ~1.35s grid of MAIN-LOCAL time, mapped to source ---
# (stepping in source time under-fills the episode: source span is longer
# than main duration, so the chat would go dark for the last ~90s)
live = []
seg_idx = 0
t_main = 2.0
while len(live) < n_target - 10 and t_main < main_dur - 1:
    t_src = src_from_main(t_main)
    # find segment covering t_src
    while seg_idx < len(segs) - 1 and segs[seg_idx]["end"] < t_src:
        seg_idx += 1
    seg = segs[min(seg_idx, len(segs) - 1)] if segs else None
    r = rng.random()
    if r < 0.25 and seg:
        phrase = key_phrase(seg["text"])
        if phrase:
            tmpl = rng.choice(BOT_FACT_TMPL)
            text = tmpl.format(q=f'"{phrase}"')
            user, role = rng.choice([(n, "bot") for n in BOTS] +
                                    [(n, "moderator") for n in MODS[:10]])
        else:
            text = rng.choice(GENERIC)
            user, role = rng.choice([(n, "regular") for n in REGS])
    elif r < 0.45:
        text = rng.choice(EMOJI_ONLY)
        user, role = rng.choice([(n, "regular") for n in REGS])
    elif r < 0.52:
        text = rng.choice(MOD_LINES)
        user, role = rng.choice([(n, "moderator") for n in MODS])
    elif r < 0.55:
        text = rng.choice(ADMIN_LINES)
        user, role = (ADMIN[0], "admin")
    else:
        text = rng.choice(GENERIC)
        user, role = rng.choice([(n, "regular") for n in REGS])
    if len(text) > 95:
        text = text[:95]
    live.append({"t": round(t_src, 2), "user": user, "role": role, "text": text})
    t_main += rng.uniform(1.1, 1.7)

messages.extend(live)
messages.sort(key=lambda m: m["t"])
# dedupe identical (user,text) back-to-back
out = []
for m in messages:
    if out and out[-1]["user"] == m["user"] and out[-1]["text"] == m["text"]:
        continue
    out.append(m)
json.dump({"episode_range": [EP_START, EP_END], "messages": out},
          open(OUT, "w"), indent=1)
print(f"wrote {OUT}: {len(out)} messages, main_dur~{main_dur:.1f}s, "
      f"pace~{main_dur/max(1,len(out)):.2f}s/msg, segs in range: {len(segs)}, "
      f"last msg src t={out[-1]['t']:.2f} (ep_end {EP_END:.2f})")
