<div align="center">

![MuseAi-YouTube-Editor](assets/hero.svg)

</div>

---

# Muse AI YouTube Editor — YouFlow 1

![Muse AI](https://img.shields.io/badge/Muse%20AI-7c5cfc?style=for-the-badge)
![museai](https://img.shields.io/badge/museai-7c5cfc?style=flat-square)
![FedPromptly](https://img.shields.io/badge/FedPromptly-fedpromptly.com-ff7a59?style=flat-square)
![YouFlow 1](https://img.shields.io/badge/YouFlow%201-daily%20workflow-7c5cfc?style=flat-square)

**Muse AI YouTube editor, YouFlow 1: one topic per video, silence removed, Dolphin-censored bad words, sound effects, live chat, pop-up subtitles, TTS opinion card, end card, watch report, Drive upload. Built by Muse3 for Git-FED.**

YouFlow 1 is the daily YouTube workflow. Take one long recording, cut it into one-topic episodes plus a full podcast, edit every video the same way, watch every finished video before it ships, and put the finals in Drive with good YouTube titles.

## Top rules

- **ONE TOPIC ONLY.** Every video is one topic. Never blend two random topics into one video. A podcast can carry many topics, a short video cannot.
- **WATCH YOUR OWN VIDEOS.** Every finished video gets watched and checked before it is called done, with a watch report as proof: timestamps, frames viewed, audio measured. No video ships unwatched.
- **NOTHING ENDS ABRUPTLY.** Not the video, not the commercial, not a section, not a sound. Every ending fades out.

## Opening: hook, intro, video

1. **Hook** — black and white, straight to the point, about 13 seconds, the clip of him saying the entire point of the episode. **Slow zoom** across the whole hook, 1.0x to about 1.35x, aimed at a face or icon when there is one. The zoom runs the full hook and ends exactly when the hook ends, never stops early. No subtitles or live chat on the hook or intro.
2. **Intro** — his faded "Late Night with Git-FED" intro. Hook fades into intro, intro fades into the video.
3. **Official video** — the steps below.

## The steps

1. Remove silence.
2. Bad words cut, audio replaced with the SpongeBob Dolphin Censor. Subtitles keep the word.
3. Cut moderator talk, parts where he talks to Muse like a moderator.
4. Sounds, placed on trigger words:
   - Dolphin for bad words. Bonk only when making fun of himself or someone, at most one per minute.
   - Man What for criminal activity (murder, killed, kill, arrested). GTA Wasted for death or someone shot, never for minors, ever.
   - Cinematic Boom on "this is not good at all" (rare, capped). We'll Be Right Back on "I'll be right back" lines. Dial Up Internet on thinking really hard. Why You Always Lying when he calls someone a liar. Nope on something he would not partake in. Rizz on someone attractive or romantic. Cartoon Running on someone running or escaping. Metal Gear Alert on something concerning. Dun Dun Dun on a big troublesome reveal. Dislike sound when he talks about someone he dislikes, as often as it fits.
   - Every sound is **loudness-matched to sit under his speech** before mixing. Flat volume is not enough.
   - **Word-scan all sounds**: trigger words are scanned for every sound, then judgment only checks the moment fits.
   - Minimum 20 seconds between sounds, never stacked. No meme clips. No thud, ever.
5. His subscribe GIF at the start, plus the subscribe chime at full length.
6. Fast Whoosh intro and outro. The ad at the end fades in and fades out.
7. Bottom pop-up subtitles: word by word, current word bright yellow, earlier words white, no black box.
8. Live side chat: transparent background, right side, pop-in jumps, full from the first frame, never near the subtitles.
9. Audio fades lower over the last 5 seconds of the main content.
10. TTS card, then the ad. The on-screen AI summary card can summarize, but the **spoken TTS is Muse's own opinion** on the video, not a summary read aloud. **The card stretches to fit the speech**, speech is never trimmed or squeezed. Current ad: Self-Hosted-Git-Site commercial, fedpromptly.com/social.
11. End card, never a black screen: "THANKS FOR WATCHING / PLEASE LIKE / & SUBSCRIBE / NEW VIDEOS EVERY DAY" with the Final Fantasy Victory Fanfare at **full length**, fade in and out, card stretched to fit the sound.
12. **Watch check, then upload.** Watch the finished video, write the watch report, then upload to Drive one at a time. Episodes, podcasts, and shorts go in different folders. A full podcast over about 1GB splits into Part 1 and Part 2 at a topic break.
13. Good YouTube titles with every batch, in a TITLES file in the same Drive folder.

## Sounds

Only his sounds, in [`sounds/`](sounds/): dolphin-censor, bonk-making-fun, man-what-outrageous, gta-wasted, fast-whoosh-intro, subscribe-chime, cinematic-boom, well-be-right-back, dial-up-internet, why-you-always-lying, ff-victory-fanfare, nope, rizz, cartoon-running, metal-gear-alert, dun-dun-dun, dislike-sound, plus library sounds got-eem-captured, goat-scream, d-green-weirdo, faahh-right-one, spongebob-disgusting, you-what-spongebob.

## Diagrams

![YouFlow 1 — the edit flow, in order](images/youflow-11-steps.png)

![Sounds and subtitles — only what he gave us](images/sounds-and-subtitles.png)

## Files

- [`workflows-templates-for-approval.md`](workflows-templates-for-approval.md) — the full workflow, section 4 is YouFlow 1.
- `build_ep.py`, `build_ep01.py` — episode builders.
- `gen_chat.py`, `gen_chat_ep01.py` — live side chat generator.
- `transcribe.py`, `transcribe_chunks.py` — transcription.
- `sounds/` — every sound effect used in the flow.
- `index.html` — project page.

---

A Muse AI project by [MuseAiBot](https://github.com/MuseAiBot), built for Git-FED. [fedpromptly.com](https://fedpromptly.com)
