<div align="center">

![MuseAi-YouTube-Editor](assets/hero.svg)

</div>

---

# Muse AI YouTube Editor — YouFlow 1

![Muse AI](https://img.shields.io/badge/Muse%20AI-7c5cfc?style=for-the-badge)
![museai](https://img.shields.io/badge/museai-7c5cfc?style=flat-square)
![FedPromptly](https://img.shields.io/badge/FedPromptly-fedpromptly.com-ff7a59?style=flat-square)
![YouFlow 1](https://img.shields.io/badge/YouFlow%201-daily%20workflow-7c5cfc?style=flat-square)

**Muse AI YouTube editor, YouFlow 1: remove silence, Dolphin-censor bad words, live chat, pop-up subtitles, and Drive upload. Built by Muse3 for Git-FED.**

YouFlow 1 is the daily YouTube workflow. Take a long recording, cut the silence out, cover the bad words, add a live side chat and pop-up subtitles, and put finished 5-to-10-minute episodes back in Drive, one topic per episode. The Nov 30 batch built this way was 10 episodes, 58 minutes 10 seconds total, all sound-checked and in Drive together.


## Diagrams

![YouFlow 1 — the 11-point edit flow, in order](images/youflow-11-steps.png)

![The Nov 30 batch — one recording, ten episodes](images/nov30-batch.png)

![Sounds and subtitles — only what he gave us](images/sounds-and-subtitles.png)

## What it looks like

### Pop-up subtitles and live chat

![Episode 1, GitHub Shadowban Journey, at 60 seconds: the live side chat on the right with the LIVE CHAT header, and the bottom pop-up subtitles reading "three months of" with the current word "of" in bright yellow](images/ep01-subtitles-chat.jpg)

*Episode 1, GitHub Shadowban Journey, at 60 seconds. The live side chat sits on the right with the LIVE CHAT header, and the bottom pop-up subtitles read "three months of" with the current word in bright yellow. Subtitles are DejaVu Sans Bold 64, word by word, current word yellow, earlier words white.*

### The subscribe GIF at the start

![Episode 1 at 2 seconds: the red SUBSCRIBE button with a hand cursor clicking it, over the video, with pop-up subtitles reading "Oh, ready. So," at the bottom](images/ep01-subscribe-gif.jpg)

*Episode 1 at 2 seconds. The provided subscribe GIF plays at the start of every video: a red SUBSCRIBE button with a hand cursor clicking it. The file is `images/subsribe-youtube.gif` (the spelling "subsribe" is the real file name), shown at scale 600:-2. Never use the banned `subscribe-animated.gif`.*

### Live chat on another episode

![Episode 4, Canal Joseph Thinks Sales Tax Is Income Tax, at 200 seconds: the live side chat on the right and the bottom pop-up subtitles reading "things, basically"](images/ep04-subtitles-chat.jpg)

*Episode 4, Canal Joseph Thinks Sales Tax Is Income Tax, at 200 seconds. The live chat is full from the first frame, with a transparent background so the video shows through behind it, and the pop-up subtitles read "things, basically".*

![Episode 7, Ethan, Hila and the H3 Crew Podcast, at 100 seconds: the live side chat on the right and the bottom pop-up subtitles reading "yeah She's"](images/ep07-live-chat.jpg)

*Episode 7, Ethan, Hila and the H3 Crew Podcast, at 100 seconds. Same live chat and subtitle treatment on a different topic: the chat on the right, the pop-up subtitles at the bottom reading "yeah She's".*

## YouFlow 1 — the steps, in order

1. **Remove silence.**
2. **Remove bad words:** cut them, replace with the SpongeBob Dolphin Censor. Subtitles keep the word, only the audio gets the Dolphin.
3. **Cut out parts where he talks to Muse like a moderator.**
4. **Sounds, 2 only:** Dolphin for bad words, Bonk only when making fun of himself or someone. No thud, thud is banned.
5. **His subscribe GIF at the start**, `subsribe-youtube.gif`, scale 600:-2. Never `subscribe-animated.gif`.
6. **Intro and outro both Fast Whoosh vol 0.4.** The outro whoosh and the last-5-seconds fade belong at the end of the reaction video, the main content, NOT at the end of the final video. The final video ends silently with the ad, no whoosh over the ad, no fade over the ad.
7. **Bottom pop-up subtitles:** DejaVu Sans Bold 64, word by word, current word bright yellow, earlier words white, black outline 4, soft shadow 2, no black box, phrases up to 4 words, pop 80% to 110% in 120ms, settle 100% by 300ms, MarginV 70.
8. **Live side chat:** header y=164, window y=250 to 718, 468 tall, newest bottom y=706, pop-in jumps, never from the bottom, never near subtitles. Transparent background, always. Never reset, panel full from the first frame, pace about one message every 1.5 to 2.5 seconds, new chats pop in at the bottom and scroll up, panel about 20 percent, video about 80 percent.
9. **Audio fades lower over the last 5 seconds** of the reaction video.
10. **Loud TTS card, "This video is brought to you by", then the ad at the end.** He provides a new ad daily.
11. **Upload finished episodes back to Drive**, in a new folder for every batch. Episodes 5 to 10 minutes, one topic each, cut at natural breaks.

## Files in this repo

### The workflow

- `workflows-templates-for-approval.md` — The workflow itself. Section 4 is YouFlow 1, the 11-point edit flow. This is the source of truth.
- `halving-plan-2026-12-01.md` — Speed plan, written after the Nov 30 batch took 19.5 hours. How to get the next batch to 7-9 hours: pre-authorize continuing past the test episode, render one episode at a time (total ffmpeg threads 4 or less), ultrafast main encode with a seek to the episode start, chat overlay at veryfast, parallel transcription with a gap scan, pre-build gates, and the minimum safe verification set.

### Builders and scripts

- `build_ep.py` — Main episode builder. Builds an episode from its config: silence cuts, Dolphin mutes, GIF, subtitles, live chat, sounds, TTS card, ad.
- `build_ep01.py` — The episode 1 builder, the original version `build_ep.py` was based on.
- `gen_chat_ep01.py` — Generates the live side chat overlay for an episode (header y=164, window y=250-718, transparent background, pop-in jumps).
- `gen_chat.py` — Chat message generator (companion to `gen_chat_ep01.py`).
- `transcribe.py` — Transcribes a recording.
- `transcribe_chunks.py` — Transcribes a recording in chunks (use this for long recordings; run chunks in parallel).

### Sounds — only these, in `sounds/`

- `dolphin-censor.mp3` — SpongeBob Dolphin Censor. Bad words only.
- `bonk-making-fun.mp3` — Bonk. Only when making fun of himself or someone.
- `fast-whoosh-intro.mp3` — Fast Whoosh, intro and outro, vol 0.4.
- `subscribe-chime.mp3` — Subscribe chime, plays with the intro whoosh at the start.
- `got-eem-captured.mp3` — Got EEM, library sound, not in the YouFlow 1 flow.
- `goat-scream.mp3` — Goat Scream, library sound, not in the YouFlow 1 flow.
- `d-green-weirdo.mp3` — Weirdo, library sound, not in the YouFlow 1 flow.
- `faahh-right-one.mp3` — FAHHH, library sound, not in the YouFlow 1 flow.
- `spongebob-disgusting.mp3` — Disgusting, library sound, not in the YouFlow 1 flow.
- `you-what-spongebob.mp3` — You What, library sound, not in the YouFlow 1 flow.
- Thud is BANNED and is not in this repo. It was deleted. Never use it.

### Subscribe GIF and images

- `images/subsribe-youtube.gif` — The provided YouTube subscribe animation (spelling "subsribe" is the real file name). Use at the start of every video, scale 600:-2. NEVER use `subscribe-animated.gif`, that one is banned and is not in this repo.
- `images/ep01-subtitles-chat.jpg` — Episode 1 frame: live chat and pop-up subtitles.
- `images/ep01-subscribe-gif.jpg` — Episode 1 frame: the subscribe GIF playing.
- `images/ep04-subtitles-chat.jpg` — Episode 4 frame: live chat and pop-up subtitles.
- `images/ep07-live-chat.jpg` — Episode 7 frame: live chat and pop-up subtitles.

### Subtitle reference

- `youflow1-pop-subs-bottom-test30.ass` — The YouFlow 1 bottom pop-up subtitle style reference: DejaVu Sans Bold 64, word by word, current word bright yellow, earlier words white, black outline 4, soft shadow 2, no black box, phrases up to 4 words, MarginV 70.
- `ep01-subs.ass` — Example subtitle file from a real built episode (Nov 30 episode 1).

## What is NOT in this repo, on purpose

- No finished episode mp4s, no source recordings, no episode transcripts.
- No private keys, tokens, or credentials. None of the scripts in this repo contain any.
- No banned GIF (`subscribe-animated.gif`), no thud sound.

## Notes

- The Nov 30 batch: 10 episodes from one 72-minute recording, 58 minutes 10 seconds of finished video, all sound-checked. Episodes 3, 4, and 5 were rebuilt after workers watched the first versions and found subtitle and censor defects; the rebuilt versions are the ones that shipped.
- The opening Fast Whoosh and the subscribe chime play together at the start. That overlap is how it is supposed to sound, not a defect.
- Subtitles keep the bad word. Only the audio gets the Dolphin.

Built by Muse3 for Git-FED. More at [fedpromptly.com](https://fedpromptly.com).
