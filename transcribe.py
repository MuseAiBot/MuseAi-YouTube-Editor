#!/usr/bin/env python3
"""Transcribe 2026-11-30 podcast audio with faster-whisper, word-level timestamps."""
import json
import time
import wave
import numpy as np
from faster_whisper import WhisperModel

AUDIO = "/home/hatch/workspace/video-editor/work/2026-11-30/audio-16k.wav"
OUT_JSON = "/home/hatch/workspace/video-editor/work/2026-11-30/transcript-words.json"
OUT_TXT = "/home/hatch/workspace/video-editor/work/2026-11-30/transcript.txt"

MODEL = "base"
t0 = time.time()
print(f"loading model {MODEL} ...", flush=True)
model = WhisperModel(MODEL, device="cpu", compute_type="int8", cpu_threads=4)
print(f"model loaded in {time.time()-t0:.1f}s", flush=True)
print("loading wav via stdlib (bypassing broken PyAV decode) ...", flush=True)
with wave.open(AUDIO, "rb") as w:
    assert w.getframerate() == 16000 and w.getnchannels() == 1, (w.getframerate(), w.getnchannels())
    frames = w.readframes(w.getnframes())
audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
print(f"audio loaded: {len(audio)/16000:.1f}s, transcribing ...", flush=True)

segments, info = model.transcribe(
    audio,
    language="en",
    beam_size=5,
    word_timestamps=True,
    vad_filter=True,
    vad_parameters=dict(min_silence_duration_ms=500),
)
print(f"detected language={info.language} prob={info.language_probability:.2f} "
      f"duration={info.duration:.1f}s", flush=True)

all_words = []
seg_list = []
n_seg = 0
for seg in segments:
    n_seg += 1
    seg_words = []
    for w in seg.words:
        entry = {"word": w.word, "start": round(w.start, 2), "end": round(w.end, 2)}
        seg_words.append(entry)
        all_words.append(entry)
    seg_list.append({
        "id": seg.id,
        "start": round(seg.start, 2),
        "end": round(seg.end, 2),
        "text": seg.text.strip(),
        "words": seg_words,
    })
    if n_seg % 20 == 0:
        print(f"  ... {n_seg} segments, {len(all_words)} words, "
              f"audio t={seg.end:.0f}s, elapsed {time.time()-t0:.0f}s", flush=True)

data = {
    "model": f"faster-whisper {MODEL} (int8, cpu)",
    "language": info.language,
    "language_probability": round(info.language_probability, 3),
    "audio_duration_s": round(info.duration, 2),
    "word_count": len(all_words),
    "segment_count": len(seg_list),
    "words": all_words,
    "segments": seg_list,
}
with open(OUT_JSON, "w") as f:
    json.dump(data, f, indent=1)

def ts(s):
    m, s = divmod(int(s), 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

with open(OUT_TXT, "w") as f:
    f.write(f"Transcript — 2026-11-30 podcast (faster-whisper {MODEL}, word timestamps in JSON)\n")
    f.write(f"Audio duration: {info.duration:.1f}s, words: {len(all_words)}\n\n")
    for s in seg_list:
        f.write(f"[{ts(s['start'])} - {ts(s['end'])}] {s['text']}\n")

print(f"DONE: {len(all_words)} words, {len(seg_list)} segments, "
      f"total {time.time()-t0:.0f}s", flush=True)
