# Sounds — all of them, triggers, optimization (updated 2026-12-14)

Every report lists every sound, used vs not used. Never omit a sound.

## SOUND EFFECT OPTIMIZATION (Git-FED definition, 2026-12-14)
SOUND SAME OR LOWER THAN VOICE (Git-FED Dec 14, 2026 ~18:14 EST): all sound effects must be the same volume as Git-FED voice or lower, never higher, never overtake his voice at all. Any sound effect above his voice = FAIL, lower it to his voice level or below and measure again. This is stricter than the old significantly-higher wording: same or lower, no exceptions.
MEMES EQUAL MIX (Git-FED Dec 14, 2026 ~18:10-18:12 EST): use an equal amount of meme images and playable meme videos (example 5 images, 5 clips). Meme IMAGES go the old way, NOT full screen, the way they were used before (small pop-up style). Meme VIDEOS/CLIPS go FULL SCREEN, take over the entire screen and everything visual, only his voice stays. Both NO SOUND, NO FADE in or out, hard in and out, voice keeps going.
No sound should be significantly higher than the other sounds, and none of them should be significantly higher than Git-FED voice. ALL sounds measured against the other sounds and against his voice, numbers side by side in the report. Any sound significantly higher than the others or significantly higher than him = FAIL, lower it and measure again. No sound ships unmeasured. Flat volume is not enough, downloads mastered hot blast over his voice.
- Target: sounds loudness-matched to sit under speech, about -24 LUFS when speech is about -25.84 LUFS integrated.
- Dislike exception: boost quiet file to match speech, then volume DOWN 25% (about -26.5 LUFS).
- Dun Dun Dun was still too loud 2026-12-13, halved in ep04 fix to about -30 LUFS under speech. Check ALL sounds the same way, no single sound singled out as the rule.
- Minimum 20 seconds between sounds, never stacked, zero overlaps. Tight Dolphin pairs allowed for two bad words close together.
- Word-scan ALL sound triggers, then judgment checks the moment fits. No comedic timing polish, placement is trigger-based.

## In-flow sounds (17)
| File | Trigger |
|---|---|
| dolphin-censor.mp3 | Bad words only. Audio replaced, subtitles keep the word. |
| bonk-making-fun.mp3 | Making fun of himself or someone. At most ONE per minute. |
| dislike-sound.mp3 | Talking about someone he dislikes. As often as fits, no tight cap. -25% volume rule above. |
| man-what-outrageous.mp3 | Criminal activity: murder, killed, kill, arrested (+ murdered/murders/kills/killing/arrest scan). 0.65x, 1.05s. |
| gta-wasted.mp3 | Death, person got shot, passed away: death, died, dead, shot, shooting, passed away. NEVER minors, EVER. Minors guard skips/logs. |
| fast-whoosh-intro.mp3 | Intro and outro whoosh, vol 0.4. |
| subscribe-chime.mp3 | Start, with intro whoosh. Full 1.72s, never shortened. |
| cinematic-boom.mp3 | "This is not good at all." Max about 3 per video, once per 60 minutes. |
| well-be-right-back.mp3 | "I'll be right back" lines. |
| dial-up-internet.mp3 | Thinking really hard. Long (12s), trim if fired. |
| why-you-always-lying.mp3 | Calls someone a liar. Long (10s), trim if fired. |
| ff-victory-fanfare.mp3 | Tail end of ALL videos, over his end card, fade in, fade out last 2s. |
| nope.mp3 | Something he would not partake in. |
| rizz.mp3 | Someone attractive, remotely sexual/romantic. |
| cartoon-running.mp3 | Running, escaping, making a run for it (running/run/escape/fleeing scan). |
| metal-gear-alert.mp3 | Something concerning. |
| dun-dun-dun.mp3 | Big reveal yet troublesome. |

## Library sounds, NOT in flow (6)
got-eem-captured.mp3 (Got EEM), goat-scream.mp3 (Goat Scream), d-green-weirdo.mp3 (Weirdo), faahh-right-one.mp3 (FAHHH), spongebob-disgusting.mp3 (Disgusting), you-what-spongebob.mp3 (You What).
man-what-original.mp3 is the untouched original, not in flow; man-what-outrageous.mp3 is the flow version.

## Banned, never use
Thud (deleted), Vine Boom, record scratch, bruh, Pokemon sounds, YouTube Popular Pack, old Nov 27 Man What recreation, banned GIF subscribe-animated.gif, meme clips WITH SOUND.

## Memes
Leo / Spider-Man and the 100 popular memes in MEMES-100.md: NO SOUND, NO FADE in or out, hard in/out, voice keeps going, length does not matter. Familiarity first. "use those 100 memes if drive" (Git-FED Dec 14, 2026): use those 100 memes in Drive, the silent 100-meme Drive folder inside Videos: https://drive.google.com/drive/folders/1w5ITNe-A67KTv-UUImXOhsVSJhDyl4By .

## Listen check
sound-scan.py listens to the whole finished video: silence scan + levels at hook/intro/main/middle/end/summary/ad/end card. Silent stretch over 2s = FAIL. Listen again after any fix. Proof in every report: number, title, sound numbers, Drive link. Show Git-FED one by one, no upload until pass.
