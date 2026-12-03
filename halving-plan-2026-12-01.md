# Halving plan — Nov 30 podcast batch (10 episodes)

Written 2026-12-01, from 5 worker audits (transcription, renders, sound checks/verification, watch+fixes, upload/overhead). Read-only investigations; nothing rebuilt, nothing uploaded.

## The batch as it ran

- **Wall: 20:15 EST Nov 30 → 15:47 EST Dec 1 = 19h 32m**
- 10 episodes, 58m 10s total, 480,918,880 bytes, Drive folder "100% edited 2026-11-30" (id `1Oy4hgwrNGbgW3Wa3YHm91Fsdzn8GWXRp`)
- Source: `2026-11-30-18-54-38.mp4`, 4322.833s (72m 03s)

## Timed breakdown (stages overlap — do not add them)

| Stage | Wall in this batch | Evidence |
|---|---|---|
| Ep01 test episode, night | ~2h 44m (20:15–23:13 Nov 30) | download ~5m, transcription attempts ~23m, render ~51m, verify 6m |
| **Overnight wait for approval** | **7h 59m (23:13 Nov 30 → 07:12 Dec 1)** | No work-folder file written in that window. Not waste — awaiting his approval. Only recoverable with pre-authorization. |
| Daytime work (07:12–15:47 Dec 1) | 8h 35m | All remaining episodes, fixes, checks, upload |
| Transcription (compute) | ~58 min tiny + ~10 min dead base + ~23 min restarts + ~15 min probes + ~4 min ep04 fix ≈ 87–110 min compute; **wall span 20:58 Nov 30 → 07:59 Dec 1 first complete transcript (11h), merged transcript 12:31** | transcribe logs; chunk timings 216–1015s per 720s chunk, 2 threads, sequential. Most of the 11h span was idle, not compute. |
| Renders (ffmpeg wall) | **~11h total** (final-invocation mains ≈9h, chat overlays ≈2h) | Per-episode final render totals: ep01 ~51m, ep02 30m, ep03 ~45m, ep04 ~86m, ep05 ~45m, ep06 ~50m, ep07 ~86m, ep08 ~21m, ep09 ~124m, ep10 ~126m |
| Sound checks + verification | Per-episode 6–32 min (~1.5h total); final batch check ~36 min; Whisper verify shell ~12–14h wall, **compute ≤1h, ~90% idle/stalled** | Build reports, final-sound-check report (581 lines), xcorr benchmark 34s/episode |
| Worker watch + fix rebuilds | Watch 44m wall; fixes 1h 47m wall; re-verify 36m; **~3h 08m total + 32m gap** | DB spawn/completion epochs; fix coordinator 17:25–19:12 |
| Restarts | **~1.5–2h lost** | R1 restart drain 08:24 (~32m render + respawn), R2 VM/service restart ~10:35 (~33m render + env rebuilds ~20–30m), R3 ep08/09/10 restarts ~45–60m |
| Drive upload | **2m 56s** (458.6 MB, ~2.73 MB/s) | Drive createdTime 15:44:05–15:47:01, sequential, one end batch. 0.25% of the wall. Nothing to fix. |

## The real bottlenecks, ranked

1. **The 8h overnight approval wait** — the single biggest item. No speed fix touches it.
2. **Render pile-up: 3–4 parallel mains at threads 4 each on a 4-core VM.** ep09 main 104 min, ep10 main 110 min, ep04 rebuild 71 min, all overlapping. Ep08's third attempt, run solo at threads 4, took 15 min for the longest episode. Same settings, pile-up 110 min vs solo 15 min.
3. **Restarts killing attached renders** — at least 6 partial renders lost 30+ min each (ep01 chat, ep02 main, ep03 main, ep07 main, ep08 ×2, ep09/ep10 earlier attempts).
4. **Transcription run sequentially on 2 of 4 threads, with dead full-file base attempts** — 9.5 min base full-file (0 words), two killed chunk restarts (~23 min wall), tiny beam-1 no-VAD dropping 99s of speech (ep04 gap 1341–1440s).
5. **Verification waste** — the Whisper verify shell's ~12h wall was idle/stall, not compute; beam-1 + beam-5 + padded windows triple-checked every span, and padded windows produced 0 true detections and 3 false alarms, each costing a forensic round.
6. **Rebuilds after the watch** — all 3 fails (ep03/04/05) were preventable pre-render by a <1 min transcript structure scan.

## What the workers measured (not guessed)

- **Threads 2 → 4: ~15% faster solo** (60s replica: 80s vs 68s). Ep10 at threads 4 took 110 min in the pile-up; ep08 at threads 4 solo took 15 min. Contention, not thread count, decided render time.
- **Ultrafast preset: ~46% faster main encode** (68s → 37s for 60s), but 4.8× file size at CRF 20 (40.7 MB vs 8.4 MB per 60s). Quality risk is small: the main encode is an intermediate; the chat-overlay pass re-encodes at medium/CRF 18 and sets final quality. Transient disk cost: a 300s main ~150–200 MB instead of ~35 MB, deleted after the chat pass.
- **Decode-from-zero: ~5 min floor per episode.** `build_ep.py` decodes the entire 4322s source for every episode (measured 309s at threads 4, 472s at threads 2, decode-only). A `-ss` seek to episode start, or pre-split source, removes it.
- **Chat overlay is a second full re-encode** at medium/CRF 18 (60s measured 143s wall). Medium → veryfast should roughly halve it.
- **xcorr template match: 34s per episode.** Whisper tiny per short window: ~3–5s + one model load (~11s warm, ~35s cold). Beam-5 costs ~nothing extra over beam-1 on sub-2s clips; the cost driver is model loads, one per script invocation.
- **Pre-build gates cost <1 min/episode** (measured 0.23s transcript structure scan + 0.07s bad-word grep for the whole 10,370-word transcript; RMS confirm ~0.3s per span; ASS coverage check <1s). They would have caught all 3 watch fails before the first render.
- **Upload: change nothing** (2m 56s).

## The halving plan

### Honest headline
Halving the 19.5h **wall** to ~9–10h requires two things together: (a) halve the daytime work, and (b) remove the 8h overnight wait with pre-authorization to continue past the test episode (or a standing "if ep01 passes, run the rest" order). Without (b), the wall stays ~15h even if every speed fix works, because 3h (ep01) + 8h (wait) + ~4.5h (halved daytime) = ~15.5h. With (b): ~3h + ~4.5h + handoffs ≈ **8–9h**.

### Changes, with expected times

| # | Change | Expected time | Saves |
|---|---|---|---|
| 1 | **Pre-authorize continuation past ep01** (his call) | Removes 8h wait | **~8h wall** |
| 2 | **Renders: one at a time, total ffmpeg threads ≤ 4.** Never overlap a render with transcription, verification Whisper, or another ffmpeg job | ~12–15 min render/ep (main ~4–5 min + chat ~6 min + TTS/card/concat ~2–4 min); 10 eps ≈ **2–2.5h** | ~8.5h of the ~11h render wall |
| 3 | **Main encode: threads 4, preset ultrafast, CRF 20, plus `-ss` seek to episode start** (`build_ep.py`) | Main ~15 min solo → ~4–5 min | Included in #2 |
| 4 | **Chat overlay: preset medium → veryfast, keep CRF 18** (`gen_chat_ep01.py:228`) | Chat ~12 min → ~6 min | Included in #2 |
| 5 | **Launch every render detached** (`setsid nohup`); keep venvs/TTS tooling in the workspace, not `/tmp` | Prevents restart losses | **~60–80 min** |
| 6 | **Transcription: 2 parallel workers, tiny, 2 threads each (~29 min) + automated gap-scan + targeted base fix of dropped stretches only (~5 min) = ~35 min total.** Or 2 parallel base workers, ~1h. Never full-file base on CPU, never beam-1 tiny without VAD on silence-heavy audio, never a fresh process per verification span. | **~35 min** (tiny route) | Wall span 11h → ~1h; compute ~87–110 min → ~35 min |
| 7 | **Pre-build gates (mandatory, in `build_ep.py` or a 1-min pre-flight script):** G1 transcript structure scan (words >2s, inter-word gaps >5s, bad-word grep, title-noun consistency); G2 RMS confirm on flagged spans; G3 targeted base re-transcription of flagged spans only; G4 ASS coverage check post-render (max inter-event gap >2s = auto-fail); G5 ad last-second luminance + outro fade vs last-word time | **<1 min/ep clean; ~5–10 min/ep if a span is flagged** | ~3 rebuilds ≈ 1h 48m wall, ~4.5 worker-hours |
| 8 | **Verification: minimum safe set, ~7 min/ep.** (1) xcorr all 4 templates (~35s); (2) bare-window beam-5 Whisper OR RMS/zero slice on every mute window (~5s each); (3) ffmpeg `volumedetect` both channels (seconds); (4) Whisper on the 12.77s summary card (~5s); (5) 3 frames (t=2s, card, ad) + ASS coverage numbers. Drop beam-1 (identical outcomes to beam-5 on short clips), drop padded windows as primary (0 true detections, 3 false alarms this batch), never re-transcribe whole episodes to check mute windows. Add a watchdog: per-window timeout + progress log + hard kill at 2× expected time. | **~1–1.5h total verification** (was ~13h wall incl. the runaway shell) | **~11h wall** (mostly the runaway verify shell) |
| 9 | **Watch: keep a short spot-watch, ~10 min/episode** (frames + sound templates) for visuals gates can't see (GIF, chat header, card text). Do not re-watch whole episodes after gates pass. | ~1.5h for 10 eps | ~1.5h vs the 44-min full watch + fix loop |
| 10 | **Upload: change nothing.** Single end batch, ~3 min. | ~3 min | 0 |

### Expected total (with pre-authorization)
Transcription ~35 min + planning/chat ~30 min + renders ~2–2.5h + verification ~1–1.5h + spot-watch ~1.5h + upload ~3 min + handoffs/idle ≈ **7–9h wall**. Without pre-authorization: ~15h wall (daytime halves, wait doesn't).

### `build_ep.py` / workflow changes
- `build_ep.py`: main ffmpeg `-threads 4`, preset `ultrafast`, CRF 20; add `-ss` seek to episode start before `-i`; add pre-build gates G1–G3 (refuse to render on flagged transcript); add ASS `[censored]` rendering note — subtitles keep the word per Git-FED 2026-12-01 (do not censor subtitles; audio Dolphin only); log start/end wall time per stage.
- `gen_chat_ep01.py:228`: chat overlay preset medium → veryfast, keep CRF 18.
- Launcher: every render via `setsid nohup`, detached; move `tts-venv` / `venv-whisper` out of `/tmp` into the workspace.
- Verification: single long-lived Whisper process (load once, reuse); xcorr first; bare-window beam-5 only; watchdog timeout on verify shells.
- Scheduler rule: total ffmpeg threads across concurrent jobs ≤ 4; never overlap render + transcription + verification ffmpeg.

## Risks / quality tradeoffs
- **Ultrafast main:** 4.8× intermediate file size at CRF 20; final quality barely moves because the chat pass re-encodes at CRF 18. If size is a concern, superfast CRF 20 is the middle ground (~25–30% faster than veryfast, ~1.5–2× size, not tested).
- **Skipping padded-window Whisper:** residual risk of a word edge audible just outside a misaligned mute window. Mitigation: keep the existing −0.15s mute_start offset and the RMS/zero slice.
- **Skipping post-build Whisper censor re-check:** residual risk of very low-level speech under the Dolphin. Mitigation: keep one bare-window Whisper check per episode as calibration, or on any window whose RMS exceeds the dolphin-only baseline.
- **Sequential renders (one at a time):** if a single render hangs, the whole batch waits. Mitigation: detached launch + watchdog + per-stage logging so a hang is visible immediately.
- **Tiny + gap-scan instead of full base transcription:** tiny can drop speech (it did, ep04). The gap-scan + targeted base fix is the safety net; if the scan is skipped, drops return. Do not skip G1–G3.
- **Pre-authorization:** removes the approval gate that caught the ep01 test. The test episode still gets built first and watched; the order is "if it passes, run the rest," not "skip the test."

## Caveats / discrepancies in the evidence
- The "11-hour Whisper check" is inconsistent with the ~06:56 EST Dec 1 VM reboot (a process with 11h46m elapsed at 07:38 cannot have survived it). Treat it as an observed anomaly with uncertain attribution, not 11h of Whisper compute. Its script, log, and results.json are gone (`/tmp` wiped).
- Threads 2→4 change timing is unverified (earliest hard evidence is the 17:39 UTC `build_ep.py` backup, already threads 4). Ep10 at threads 4 gained nothing measurable in the pile-up.
- The 06:55 EST Dec 1 VM reboot could not be verified; only the 15:33 UTC (10:33 EST) reboot is documented. The `/tmp` wipe is explained by either.
- Build reports mix UTC/EST labels; all times above use file mtimes / Drive timestamps as ground truth.

## Open items found by the workers (not in the original brief)
1. **Ep04 still has an unrepaired dropped stretch: source 1731.45–1743.85 (12.4s).** One garbage long word "out." (12.4s), audio RMS −23.5 dB mean / −7.1 dB max (continuous loud speech; true silence is −66.6 dB), not inside any silence cut. The rebuilt ep04 renders it as one 11.15s subtitle event (final 348.14–359.29s) — a frozen subtitle of the same class as ep05's fail. Fix: base re-transcribe 1731–1744 (~2 min), splice, rebuild ep04 once more — or accept one frozen subtitle near the end. Git-FED's call.
2. **Ep05's transcript fixes were never merged into the main `transcript-words.json`** (ships→chips, "as" splice, goddamn blanking live only in `ep05-fix/ep05-words.json`). Any future rebuild from the default words file reintroduces all three errors. Merge them.
3. **Bad-word list: confirm "goddamn" in or out with Git-FED once.** The ep05 "goddamn" fail was a standards mismatch (plan doc excluded hell/damn/goddamn), not a detection failure.
