#!/usr/bin/env python3
"""Chunked transcription with resume. Loads base model once, transcribes
12-min chunks sequentially, flushes partial results after each chunk so an
OOM kill loses at most one chunk. Re-run to resume."""
import json
import os
import time
import wave
import glob
import numpy as np
from faster_whisper import WhisperModel

WORK = "/home/hatch/workspace/video-editor/work/2026-11-30"
OUT_JSON = os.path.join(WORK, "transcript-words.json")
OUT_TXT = os.path.join(WORK, "transcript.txt")
PARTIAL = os.path.join(WORK, "transcript-partial.json")
MODEL = "tiny"

chunk_files = sorted(glob.glob(os.path.join(WORK, "chunks", "chunk-*.wav")))
offsets = [i * 720.0 for i in range(len(chunk_files))]

done = {}
if os.path.exists(PARTIAL):
    with open(PARTIAL) as f:
        done = json.load(f)
    print(f"resuming: {len(done)} chunks already done: {sorted(done)}", flush=True)

t0 = time.time()
print(f"loading model {MODEL} (int8, 2 threads, no VAD) ...", flush=True)
model = WhisperModel(MODEL, device="cpu", compute_type="int8", cpu_threads=2)
print(f"model loaded in {time.time()-t0:.1f}s", flush=True)

for path, offset in zip(chunk_files, offsets):
    name = os.path.basename(path)
    if name in done:
        continue
    print(f"--- {name} (offset {offset:.0f}s) ...", flush=True)
    ct0 = time.time()
    with wave.open(path, "rb") as w:
        frames = w.readframes(w.getnframes())
    audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
    segments, info = model.transcribe(
        audio, language="en", beam_size=1, word_timestamps=True,
    )
    seg_list, words = [], []
    for seg in segments:
        sw = [{"word": w.word, "start": round(w.start + offset, 2),
               "end": round(w.end + offset, 2)} for w in seg.words]
        words.extend(sw)
        seg_list.append({"id": seg.id, "start": round(seg.start + offset, 2),
                         "end": round(seg.end + offset, 2),
                         "text": seg.text.strip(), "words": sw})
        if len(seg_list) % 10 == 0:
            print(f"    {name}: seg {len(seg_list)} audio t={seg.end + offset:.0f}s "
                  f"elapsed {time.time()-t0:.0f}s", flush=True)
    done[name] = {"segments": seg_list, "words": words,
                  "lang_prob": round(info.language_probability, 3)}
    with open(PARTIAL, "w") as f:
        json.dump(done, f)
    print(f"    {name}: {len(words)} words, {len(seg_list)} segments, "
          f"chunk took {time.time()-ct0:.0f}s, total elapsed {time.time()-t0:.0f}s",
          flush=True)
    del audio, segments

# merge in order
all_words, all_segs = [], []
for name in sorted(done):
    all_segs.extend(done[name]["segments"])
    all_words.extend(done[name]["words"])

data = {
    "model": f"faster-whisper {MODEL} (int8, cpu)",
    "language": "en",
    "audio_duration_s": 4322.79,
    "word_count": len(all_words),
    "segment_count": len(all_segs),
    "words": all_words,
    "segments": all_segs,
}
with open(OUT_JSON, "w") as f:
    json.dump(data, f, indent=1)

def ts(s):
    m, s = divmod(int(s), 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

with open(OUT_TXT, "w") as f:
    f.write(f"Transcript — 2026-11-30 podcast (faster-whisper {MODEL}, word timestamps in JSON)\n")
    f.write(f"Audio duration: 4322.8s, words: {len(all_words)}\n\n")
    for s in all_segs:
        f.write(f"[{ts(s['start'])} - {ts(s['end'])}] {s['text']}\n")

print(f"DONE: {len(all_words)} words, {len(all_segs)} segments, "
      f"total {time.time()-t0:.0f}s", flush=True)
