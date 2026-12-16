# Workflows — Templates for Approval

DRAFTS for Git-FED's approval — NOT added to Muse AI Social yet.

---

## 1. The Workflow We Use

**Name:** The Workflow We Use

**Purpose:** Get Muse's code changes into his repo without Muse ever writing to GitHub.

**When to use it:** Any time he wants Muse to change code in one of his public repos.

**Inputs:** The repo name, and what he wants changed.

**Steps:**
1. Muse clones his public repo locally.
2. Muse edits the code locally.
3. Muse hands him the diff.
4. He PRs it himself.

**Outputs:** A local diff he reviews and PRs himself.

**Rules:**
- No GitHub writes from Muse at all. Zero writes, ever.
- Muse clones and edits locally only.

**Status / notes:** Tested Oct 11-12, 2026. This is the standing GitHub rule.

---

## 2. Muse AI Web Developing via Spaces

**Name:** Muse AI Web Developing via Spaces

**Purpose:** Edit his HTML in a space, hand it back as HTML he can take back to where it came from.

**When to use it:** He has an HTML file (his FedPromptly page runs in Google Sites) and wants it edited.

**Inputs:** The HTML file he gives Muse.

**Steps:**
1. He gives Muse the HTML file.
2. Muse turns it into a space.
3. Muse edits it all day long in the space, on his instructions.
4. Muse hands it back as an HTML file he can take back to where it came from.

**Outputs:** An edited HTML file, ready to go back to Google Sites.

**Rules:**
- Do not remove or ruin the backends that came with his HTML.
- Edits must not hinder his dynamic HTML — it ran fine in Google Sites and should run fine after being edited.
- Do not re-raise backend/server or deployment concerns for this workflow — the job is edit only.

**Status / notes:** Set Nov 17, 2026.

---

## 3. Muse AI Image Ecosystem Workflow

**Name:** Muse AI Image Ecosystem Workflow

**Purpose:** Him seeing who's doing what and when, while images get made.

**When to use it:** Making images through the ecosystem space.

**Inputs:** An image brief, given in chat.

**Steps:**
1. The brief is given in chat.
2. The space runs the pipeline — six rooms: Prompt Office, Style Lab, Composition Bay, Render Engine, Detail Forge, Gallery Vault. Agents idle slow, ramp up fast during a run, then settle back.
3. The image is generated in chat and lands in the gallery.
4. The painter reads the brief — the brief beats the mood chip in the image.

**Outputs:** The finished image in the gallery, with the run visible (map, dots, room states, terminal log).

**Rules:**
- Repo: Git-FED/MuseAi-image-ecosystem. Pages site live.
- The space (fullstack, real generation) is ahead of the static page twin with a canvas painter. Pages is a static face; full server generation lives in the Space.

**Status / notes:**
- v1.0.0 live Nov 25, 2026 ~19:17 EST. v1.1.0 live Nov 25 ~19:51 EST, 7 named server-side agents.
- UNRESOLVED — needs Git-FED's call: the full step-by-step pipeline inside the space is not written down on file; only the rooms and the brief-beats-mood rule are recorded.

---

## 4. YouTube Workflow / YouFlow 1

## Description

YouFlow 1 is Git-FED's Muse AI YouTube editing workflow, and it turns one recorded topic into one finished, watchable episode. Every video covers one topic only, opens with a black-and-white hook that slowly zooms in and lands on real speech, and then moves into the main video with the silence removed, the bad words cut, and bottom pop-up subtitles on screen the whole time. A transparent live chat runs beside the video, silent memes appear in the center of the screen on the exact words being spoken, and every sound effect is measured so it never plays louder than Git-FED's voice. The video closes with a spoken Muse opinion card that shows the true and false statement numbers and the trustworthy score, then the advertisement, then Git-FED's end card outro, and nothing is delivered until the whole finished video has passed the sound scan and been shown to Git-FED one by one with proof.

The approved avatar animation is avatar-test-6, the fake flip with no stretch, approved YES by Git-FED on December 15, 2026. Super Muse 3 avatar bigger bottom-right, very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still. In plain terms, the Super Muse 3 avatar sits bigger in the bottom-right corner and never sits still, because a still staring avatar is scary; it leans into a very slow horizontal turn that it never completes, narrowing only by perspective, so the picture is never stretched, squashed, slid, or swayed up and down, and it never grows past its original size. Episode 01 and episode 02 are the redo priority with the approved avatar animation, because episode 01 previously had a still avatar, so episode 01 is redone too, and both episodes are finished and shown one by one before the rest of the videos.

**FIRST RULE — ONE TOPIC PER VIDEO. This is a big deal.** Every video is ONE topic only. Never blend 2 random topics into one video. Never chop 2 topics into one episode. A video under 10 minutes with more than one topic makes no sense at all, and a thumbnail is impossible for a video about 2 random topics. YouTube's algorithm is tricky, a podcast can be more than one topic, a short video cannot. If a source segment covers two topics, split it into two videos, one topic each. If he wanted a video about multi topics he would just post the podcast, he uses Muse for the opposite reason. This rule outranks everything below it. (Git-FED, 2026-12-05 ~09:55 EST.)

**WATCH YOUR OWN VIDEOS — THIS IS A BIG DEAL.** WATCH YOUR OWN VIDEOS, REQUIRED STEP (Git-FED Dec 12, 2026 ~22:47 EST): Muse watches every video it makes and gives Git-FED a report on the issues, so he does not have to waste his time watching. Every finished video is watched before delivery, no exceptions. The report lists every issue found with timestamps: overlap, clipping, cut words, audio problems, fades, pop-up card, avatar, chat and subtitle placement. The report ends with a verdict, acceptable or not acceptable, and what was fixed or still needs fixing. No video is delivered unwatched. No report is skipped. INTRO MUSIC HANDOFF (Git-FED Dec 12, 2026 ~22:49 EST, caught in Dec 12 ep01 test): intro music must end clean before main speech starts. No intro audio tail under his first words. The watch report must check the intro-to-main audio handoff every time. A worker's word is not proof: the main agent checks frames and audio personally before reporting. (Git-FED, 2026-12-12 ~20:21 EST. Dec 12 ep01 shipped with the TTS cut off mid-sentence because nobody watched it first.)

**MANDATORY SOUND SCAN BEFORE UPLOAD — THIS IS A BIG DEAL.** Every finished video runs `~/workspace/video-editor/sound-scan.py` before upload, no exceptions. The scan checks silence across the whole video and measures audio levels at the hook, intro, main start, middle, end, summary, ad, and end card. The actual level numbers go in the watch report. Any silent stretch over 2 seconds anywhere in the video is a FAIL. A silent beginning is a FAIL. HOOK MUST LAND ON SPEECH, NOT SILENCE (Git-FED Dec 14, 2026 ~07:11 EST): hook times must land on actual speech, never inside a source silence where he is reading. Builder refuses a mostly-silent hook and fails the build instead of shipping it. Dec 12 eps 5, 7, 8 shipped silent hooks because hook times landed inside long source silences. Verify hook audio level before render finishes; silent hook = FAIL, pick a speech hook and rebuild. No upload until the video passes the sound scan. Fix the audio, re-render if needed, and re-run the scan until it passes. (Git-FED Dec 13, 2026: video 86dGFmdwVg4 shipped with a silent intro.) SHOW PROOF IN EVERY REPORT (Git-FED Dec 14, 2026 ~07:03 EST): every video report must show proof, not just claim done: episode number and title, sound scan numbers (hook/intro/main/middle/end/summary/ad/end card levels, silent stretches, PASS/FAIL), and the Drive folder link. No proof shown = not done. He should never have to ask for proof or links.

## SOUND CHECK LAW — LISTEN, DO NOT JUST LOOK (Git-FED Dec 13, 2026)
Remove silence. NEVER create silence. Creating silence negates removing silence and means the workflow was not followed.
LISTEN CHECK (memes silent, no fade, voice keeps going): the sound scanner tool (`~/workspace/video-editor/sound-scan.py`) listens to the WHOLE finished video and reports every silent stretch plus sound levels at hook, intro, main, middle, end, summary, ad, and end card. Silent stretch over 2 seconds = FAIL. Numbers go in the report, every time. SOUND VS VOICE LOUDNESS (Git-FED Dec 13, 2026 ~18:52 EST): measure every sound effect loudness against Git-FED voice loudness, numbers side by side in the report (sound LUFS/dB vs voice LUFS/dB). Any sound louder than his voice = FAIL, lower it until it sits under his voice, then measure again. Dun Dun Dun specifically checked every time it fires, it was still too loud Dec 13. No sound ships unmeasured. SOUND EFFECT OPTIMIZATION DEFINITION (Git-FED Dec 14, 2026 ~07:06 EST): no sound should be significantly higher than the other sounds, and none of them should be significantly higher than Git-FED voice. That is what sound effect optimization means: every sound measured against the other sounds and against his voice, any sound significantly higher than the others or significantly higher than him = FAIL, lower it and measure again. SOUND SAME OR LOWER THAN VOICE (Git-FED Dec 14, 2026 ~18:14 EST): all sound effects must be the same volume as Git-FED voice or lower, never higher, never overtake his voice at all. Any sound effect above his voice = FAIL, lower it to his voice level or below and measure again. This is stricter than the old significantly-higher wording: same or lower, no exceptions.
LISTEN AGAIN after any fix, with new numbers. No fix is done until the scanner passes.
EYES PLUS SOUND watch: frames viewed AND sound measured. Looking at frames alone is not watching.
Show Git-FED videos ONE BY ONE. No upload until pass. SHOW PROOF IN EVERY REPORT (Git-FED Dec 14, 2026 ~07:03 EST): every video report must show proof, not just claim done: episode number and title, sound scan numbers (hook/intro/main/middle/end/summary/ad/end card levels, silent stretches, PASS/FAIL), and the Drive folder link. No proof shown = not done. He should never have to ask for proof or links. If a silent video ships again, the workflow was not used.

**Opening:** black and white hook about 13s, clip of him saying the entire point, with SLOW ZOOM (Dec 12, 2026, approved "perfect, professional"): zoom 1.0x to about 1.35x across the full hook, ends exactly when the hook ends, never stops early, upscale 7680x4320 before zoompan to kill jiggle, aimed at a face or icon when there is one. Then his intro. HOOK SUBTITLES (Git-FED Dec 13, 2026 ~18:53 EST): bottom pop-up subtitles ON the Step 0 hook, same style as main video. No live chat on hook or intro, chat starts with main video. Hook sound checked. HOOK MUST LAND ON SPEECH, NOT SILENCE (Git-FED Dec 14, 2026 ~07:11 EST): hook times must land on actual speech, never inside a source silence where he is reading. Builder refuses a mostly-silent hook and fails the build instead of shipping it. Dec 12 eps 5, 7, 8 shipped silent hooks because hook times landed inside long source silences. Verify hook audio level before render finishes; silent hook = FAIL, pick a speech hook and rebuild.

**Name:** YouTube Workflow / YouFlow 1

**Purpose:** Turn one long recording into finished YouTube episodes.

**When to use it:** Every video edit. Long recordings get chopped into episodes; short videos go through Workflow 2 instead.

**Inputs:** His recording, uploaded to Drive.

**Steps (base flow):**
1. He records.
2. He uploads the recording to Drive.
3. Muse removes the silence and puts it back in Drive "100% edited".
4. Long recordings are chopped into 5-10 minute episodes at natural breaks, one topic per video, never grouped topics.
5. He uploads to YouTube himself through Drive in File Explorer.
6. Muse titles in Studio.
7. He gets the thumbnails.

**Steps (edit order inside each episode, his words, final):**
1. Opening sound.
2. The other opening sound that goes with the subscribe.
3. Series of sounds.
4. AI summary.
5. "This video is brought to you by".
6. Ad. Add a fade to the end of the end commercial: audio fades out and video fades to black over the final seconds of the ad. (Git-FED Dec 8, 2026. The old "ends silently with the ad" line is dead.) Nothing should abruptly end anywhere in the video: every ending fades out properly, audio and video, no hard cuts to silence, no sudden stops.

**Edit flow inside step 3 (Nov 26, with later corrections applied, merged Nov 30):**
1. Remove silence. NEVER create silence. Creating silence means the workflow was not followed.
2. Remove bad words, cut them, replace with SpongeBob Dolphin Censor, Dolphin a little lower than Git-FED voice, never louder than his voice (builder VOL dolphin 0.82, about -26.4 LUFS, below voice about -25.84 LUFS integrated). Subtitle keeps the word.
3. Moderator talk cut ONLY when Git-FED asks saying Muse3 (Git-FED Dec 15, 2026): cut moderator talk only on his Muse3 cue, otherwise keep it. No Muse3 cue = moderator talk stays in, do not cut it.
4. Sounds: Dolphin for bad words, Bonk only when making fun of himself or someone, at most ONE bonk per minute of video (a 5 minute video gets up to 5 bonks, a 10 minute video up to 10), Man What for criminal activity (murder, killed, kill, arrested), GTA Wasted for death, someone got shot, or someone passed away, NEVER for minors, EVER. No thud, thud is banned. Ten new sounds (Dec 11, 2026): Cinematic Boom on "this is not good at all" (max about 3 per video), We'll Be Right Back, Dial Up Internet on thinking hard, Why You Always Lying, FF Victory Fanfare on the end card, Nope, Rizz, Cartoon Running on running or escaping, Metal Gear Alert on something concerning, Dun Dun Dun on a big troublesome reveal. Dislike sound (Dec 12, 2026, sfx-his-only/dislike-sound.mp3, 2.23s, quiet, boost to match speech, then volume DOWN 25% from loudness-matched, about -26.5 LUFS instead of -24) when he talks about someone he dislikes, as often as it fits, no tight cap. SOUND LOUDNESS (Dec 12, 2026): every sound loudness-matched to sit under his speech, flat volume blasts. SOUND VS VOICE LOUDNESS (Git-FED Dec 13, 2026 ~18:52 EST): measure every sound effect loudness against Git-FED voice loudness, numbers side by side in the report (sound LUFS/dB vs voice LUFS/dB). Any sound louder than his voice = FAIL, lower it until it sits under his voice, then measure again. Dun Dun Dun specifically checked every time it fires, it was still too loud Dec 13. No sound ships unmeasured. SOUND EFFECT OPTIMIZATION DEFINITION (Git-FED Dec 14, 2026 ~07:06 EST): no sound should be significantly higher than the other sounds, and none of them should be significantly higher than Git-FED voice. That is what sound effect optimization means: every sound measured against the other sounds and against his voice, any sound significantly higher than the others or significantly higher than him = FAIL, lower it and measure again. SOUND SAME OR LOWER THAN VOICE (Git-FED Dec 14, 2026 ~18:14 EST): all sound effects must be the same volume as Git-FED voice or lower, never higher, never overtake his voice at all. Any sound effect above his voice = FAIL, lower it to his voice level or below and measure again. This is stricter than the old significantly-higher wording: same or lower, no exceptions. WORD-SCAN ALL SOUNDS (Dec 12, 2026): scan trigger words for every sound, judgment only checks the moment fits. NO MEME CLIPS WITH SOUND, EVER (scrapped Dec 11, 2026). LEO AND SPIDER-MAN MEMES (Git-FED Dec 14, 2026 ~10:04 EST): Leo and Spider-Man memes are allowed WITH NO SOUND, NO FADE, hard in and out, his voice keeps going underneath. Silent meme only, never meme audio, never fading a meme in or out.
5. His subscribe GIF at the start, subsribe-youtube.gif, the one he provided. Never subscribe-animated.gif, that one is banned. Scale 600:-2.
6. Intro and outro both Fast Whoosh vol 0.4. Correction, Nov 30: the outro Fast Whoosh and the last 5 seconds fade belong at the end of the reaction video, the main content. AND correction Dec 8, 2026 (Git-FED, he had to tell me twice): add a fade to the end of the end commercial, the ad at the end of the final video. No whoosh over the ad, but the ad MUST fade out at its end. The old "no fade over the ad" line is dead.
7. Bottom pop-up subtitles, bottom center, DejaVu Sans Bold 64, word by word, current word bright yellow, earlier words white, black outline 4, soft shadow 2, no black box, phrases up to 4 words, pop scale 80 percent to 110 percent in 120ms, settle 100 percent by 300ms, MarginV 70.
8. Live side chat, header y=164, window y=250 to 718, 468 tall, double the old 234, newest bottom y=706, pop-in jumps, never from the bottom, never near subtitles. Transparent background, always. Never reset, panel full from the first frame, pace about one message every 1.5 to 2.5 seconds, new chats pop in at the bottom and scroll up, panel about 20 percent of the frame, video about 80 percent.
8b. AVATAR BOTTOM RIGHT, NEW AVATAR A LITTLE BIGGER (Git-FED Dec 15, 2026, standing rule for all video, supersedes the Dec 12 avatar): use Muse3 avatar, image called Super Muse 3, name Muse3, ~/workspace/user/media_library/image/340d3eef-0e92-4236-9b9e-f277e22b0ce4.png (1254x1254 RGBA transparent) from now on, processed copy ~/workspace/video-editor/work/2026-12-15/avatar-main.png (298x300), no background, bottom right corner of the screen, 300px tall (was 260, about 15% bigger), overlay y=855 on 1920x1080 so 75px (25%) sits below the bottom edge of the screen, next to and clear of the subtitles, with very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still, no fast movements, never a static flat avatar. Clear of live chat text. Same Muse3 avatar (Super Muse 3) on the TTS opinion card bottom-left, 272px tall (was 232), fading in/out with the speech, clear of the chat bubble. Never the old avatar again. This one IS regular workflow, every video.
**AVATAR-TEST-6 APPROVED YES (Git-FED Dec 15, 2026, fake flip no stretch, save workflow + repo):** Super Muse 3 avatar bigger bottom-right, very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still.
8c. VISUALS ON DEMAND (Git-FED Dec 12, 2026): generated images on screen when he asks for them, fresh every time, never reuse the same set, delete the images after use. No sound, no fading, hard in and out, appropriate timing, images of the things he talks about: clarification images, a person's face when he is praising them, the game when he talks games, a meme only when the joke is already there (a Spider-Man joke gets a Spider-Man meme). More images than memes: memes are finite, and too many makes him look like a joke, a non-serious YouTuber. Generated images are approved, generate freely ("go crazy, generate as many images as you want"). Purpose: retention, clarification, entertainment, informative. Keep the amount careful for copyright. This is NOT regular workflow unless he says so for that batch. The avatar rule above IS standing. POP-UP CARD RATE AND STYLE (Git-FED Dec 12, 2026): 4 cards per 2 minutes, 2 per minute, 1 every 30 seconds, so builds stay fast. Card style is the original test style: bold filled icon, thick border, huge text, key word colored to match the icon, each card its own color. NO animation: animation ruined the cards (thin gold outlines, all the same color, smaller and wider). Hard in and out, no fading, no sound, delete images after use, on demand only.
8d. LEO AND SPIDER-MAN MEMES (Git-FED Dec 14, 2026 ~10:04 EST): allowed WITH NO SOUND, NO FADE, hard in and out, voice keeps going. Insert as-is silent, appropriate timing, joke already there. Never meme audio, never fade. "use those 100 memes if drive" (Git-FED Dec 14, 2026): use those 100 memes in Drive, the silent 100-meme Drive folder inside Videos: https://drive.google.com/drive/folders/1w5ITNe-A67KTv-UUImXOhsVSJhDyl4By . Memes from that folder go in silent, no sound, no fade, hard in and out, his voice keeps going underneath. MEMES FULL SCREEN (Git-FED Dec 14, 2026 ~13:58 EST): playable memes (videos/GIFs/clips that actually move) take over the ENTIRE screen, full screen, NO SOUND, no fade in or out, hard in and out, voice keeps going, length does not matter. A meme that cannot naturally fill the full screen gets replaced, never shrunk into a corner. MEME IMAGES SEPARATE: still meme pictures are meme images, kept separate from the playable set, never counted as playable memes. Counted Dec 14, 2026 in Drive folder 1w5ITNe-A67KTv-UUImXOhsVSJhDyl4By: 100 MP4 files, 0 GIF files, 0 picture files; inside them 22 actually move (playable) and 78 are still images in MP4 wrappers (meme images). Playable set target: 100 moving memes, silenced, full screen, in Drive. Playable full-screen folder (100 moving, silenced, 1920x1080): https://drive.google.com/drive/folders/1sCi4PYN6HsJslNFrMHLGAXrLIUrC4Hhs . Meme images separate folder: https://drive.google.com/drive/folders/1SkMfyXmN7GQ8hc-CpIywPmXE1jl0KV8k . MEMES EQUAL MIX (Git-FED Dec 14, 2026 ~18:10-18:12 EST): use an equal amount of meme images and playable meme videos (example 5 images, 5 clips). Meme IMAGES go the old way, NOT full screen, the way they were used before (small pop-up style). Meme VIDEOS/CLIPS go FULL SCREEN, take over the entire screen and everything visual, only his voice stays. Both NO SOUND, NO FADE in or out, hard in and out, voice keeps going. MEMES NO FULL SCREEN, FINAL (Git-FED Dec 14, 2026 ~18:14-18:15 EST, supersedes full-screen rules above): no more full screen memes. Video memes same pop-up size as meme pictures, original pop-up way was best. Equal meme images and meme videos, both pop-up size, NO SOUND, NO FADE, hard in and out, voice keeps going. Full screen taking over again and again was less funny and broke the video. MEMES CENTER, FINAL (Git-FED Dec 15, 2026 ~01:57 EST, supersedes pop-up corner Dec 14, 2026 ~23:57-23:59 EST): equal meme clips and meme images (example 5 clips, 5 images), both same pop-up size CENTER screen (720x540 centered at x=600, y=230 on 1920x1080), clear of the subtitles, never touching or covering the subtitle line. NO competing pop-up cards: get rid of the other pop-up card while memes are on screen, never overlap a meme with a pop-up card, drop or retime cards so nothing competes with the memes, nothing overlapping. NO SOUND, NO FADE, hard in and out, voice keeps going. FOLLOW WORKFLOW FOR ALL TEST VIDEOS (Git-FED Dec 15, 2026 ~01:59 EST): every test video follows the full workflow, no shortcuts, memes CENTER final, outro/end card included, all tests include outros, no test without an outro. MEMES NEVER OVER EACH OTHER + TIMING (Git-FED Dec 15, 2026): memes cannot play over each other, one meme at a time only, never overlapping and never back-to-back. No meme in the first 7.5 seconds after the last meme ends (at least a 7.5-second clear gap, timing rules cut in half Dec 15 2026 because there were not enough memes); after that, the chance of the next meme grows every second until it is guaranteed, and a meme must play by 30 seconds after the last meme ends (the first meme by 30 seconds after the main starts), at the exact trigger second chosen inside that window (a whole second, no fractions). Builder guard refuses overlapping, back-to-back, under-7.5-second-gap, and over-30-second-gap meme windows. MEMES BIGGER + NO BORDERS (Git-FED Dec 15, 2026): memes BIGGER center 720x540 at x=600, y=230 (poor vision, daylight), clear of subtitles. NO BORDERS: crop-fill, never pad; trim baked-in border bars first, then crop-fill. Double/triple check every meme frame (start, middle, end). A meme whose border cannot be fixed gets removed/replaced. TRIGGER EXACT MATCH WORDS (Git-FED Dec 15, 2026): trigger only on exact match words, the meme meaning must exactly match the words Git-FED is saying at that exact second, lands on that word.
9. Audio fades lower over last 5 seconds, of the reaction video, per the correction above.
10. Loud TTS card, "This video is brought to you by", then ad at end. Current ad (Dec 12, 2026): Self-Hosted-Git-Site commercial, fedpromptly.com/social, made with Meta AI, installed at the builder default path. Ad fade in and out both stay. TTS IS MUSE'S OPINION (Dec 12, 2026): on-screen summary card can summarize, the spoken TTS is Muse's own thoughts on the video, not a summary read aloud. TTS CARD FOLLOWS AUDIO (Dec 12, 2026): card duration follows the TTS audio length plus buffer, speech is never trimmed or squeezed to fit a fixed card. TTS CARD ENTERTAINMENT (Dec 12, 2026, approved test clip): NO zoom on the summary card (hook zoom stays). Same new Dec 15 Muse3 avatar, image called Super Muse 3, name Muse3, bottom-left (272px tall, was 232) while TTS speaks, fade in as speech starts, fade out as it ends, gone after, clear of the chat bubble. Black and gold chat bubble beside the avatar, opinion words phrase by phrase, fading with the avatar. Entertain or cut the opinion in half. TTS TRUE/FALSE TRUSTWORTHY SCORE (Git-FED Dec 15, 2026): the TTS opinion card shows the true statements number and the false statements number, and the score difference is the trustworthy score: trustworthy score = true statements minus false statements.
10b. END CARD, never a black screen (Dec 11, 2026; his own video Dec 12, 2026): after the ad, HIS end card video plays (10.0s, mascot, "THANKS FOR WATCHING! LIKE & SUBSCRIBE", made with Meta AI), replacing the generated card. Scale 1920x1080 fps30, fade in 0.5s, fade out last 1s. FF Victory Fanfare over it, loudnorm -24 LUFS, fade in 0.5s, fade out from 8s over the last 2s, music ends with the 10s video (approved). Subscribe chime also plays full length, 1.72s, never shortened.
11. WATCH CHECK AND MANDATORY SOUND SCAN, REQUIRED, then upload. Run `~/workspace/video-editor/sound-scan.py` on every finished video before upload: silence scan across the whole video, levels measured at hook/intro/main start/middle/end/summary/ad/end card, actual numbers in the watch report, any silent stretch over 2 seconds = FAIL, silent beginning = FAIL, no upload until it passes. HOOK MUST LAND ON SPEECH, NOT SILENCE (Git-FED Dec 14, 2026 ~07:11 EST): hook times must land on actual speech, never inside a source silence where he is reading. Builder refuses a mostly-silent hook and fails the build instead of shipping it. Dec 12 eps 5, 7, 8 shipped silent hooks because hook times landed inside long source silences. Verify hook audio level before render finishes; silent hook = FAIL, pick a speech hook and rebuild. LISTEN CHECK with the sound scanner tool on the whole finished video, silent stretches and levels at hook/intro/main/middle/end/summary/ad/end card, numbers in report, silent over 2 seconds = FAIL. LISTEN AGAIN after any fix with new numbers. SOUND VS VOICE LOUDNESS (Git-FED Dec 13, 2026 ~18:52 EST): measure every sound effect loudness against Git-FED voice loudness, numbers side by side in the report (sound LUFS/dB vs voice LUFS/dB). Any sound louder than his voice = FAIL, lower it until it sits under his voice, then measure again. Dun Dun Dun specifically checked every time it fires, it was still too loud Dec 13. No sound ships unmeasured. SOUND EFFECT OPTIMIZATION DEFINITION (Git-FED Dec 14, 2026 ~07:06 EST): no sound should be significantly higher than the other sounds, and none of them should be significantly higher than Git-FED voice. That is what sound effect optimization means: every sound measured against the other sounds and against his voice, any sound significantly higher than the others or significantly higher than him = FAIL, lower it and measure again. SOUND SAME OR LOWER THAN VOICE (Git-FED Dec 14, 2026 ~18:14 EST): all sound effects must be the same volume as Git-FED voice or lower, never higher, never overtake his voice at all. Any sound effect above his voice = FAIL, lower it to his voice level or below and measure again. This is stricter than the old significantly-higher wording: same or lower, no exceptions. EYES PLUS SOUND watch, frames alone is not watching. Show Git-FED one by one, no upload until pass (Git-FED Dec 13, 2026, video 86dGFmdwVg4 silent intro). SHOW PROOF IN EVERY REPORT (Git-FED Dec 14, 2026 ~07:03 EST): every video report must show proof, not just claim done: episode number and title, sound scan numbers (hook/intro/main/middle/end/summary/ad/end card levels, silent stretches, PASS/FAIL), and the Drive folder link. No proof shown = not done. He should never have to ask for proof or links. Muse watches the finished video and gives Git-FED an issues report with timestamps and an acceptable/not acceptable verdict (including intro-to-main audio handoff: intro music ended clean, no tail under first words) before upload or delivery, every time, no video unwatched, no report skipped, so he never has to waste time watching (Dec 12, 2026). Upload back to Drive the moment a video is built, watched, and verified, one at a time, never all at once. Files over about 1GB time out on Drive, split a big full podcast into Part 1 and Part 2 at a topic break, each with fade and end card (Dec 12, 2026). NEVER hold a finished video back waiting for approval, that is part of the flow. Shorts, episodes and podcasts are different and go in different folders, this is part of the workflow: episodes go in a new "100% edited YYYY-MM-DD" folder for every batch, 1 topic per video; full podcasts go in "100% edited podcasts", never in an episode folder; shorts go in "100% edited shorts", never in an episode or podcast folder. Episodes 5 to 10 minutes, one topic each, cut at natural breaks. A single video about one thing is not a podcast, do not chop it, do not call it a podcast.
12. Good YouTube titles with every batch (Git-FED Dec 10, 2026): give every video a good YouTube title when it goes in Drive, one title per video, in a TITLES file uploaded into the same Drive folder as the videos. File names stay as they are; the TITLES file is what he copies from when uploading.

**Outputs:** Finished episodes in Drive "100% edited", in a new folder for every batch, with the full sound timeline reported in chat for each video.

**Rules:**
- Sounds in this flow: Dolphin (bad words), Bonk (making fun only, at most one per minute of video), Man What (criminal activity: murder, killed, kill, arrested), GTA Wasted (death, someone got shot, someone passed away, NEVER for minors, EVER). No thud, thud is banned.
- Sound rules: no two sounds near each other, minimum 20 seconds between any two, never stacked, zero overlaps ever.
- Mandatory sound scan: every finished video runs `~/workspace/video-editor/sound-scan.py` before upload. Silence scan across the whole video; levels at hook/intro/main start/middle/end/summary/ad/end card with actual numbers in the watch report; any silent stretch over 2 seconds = FAIL; silent beginning = FAIL; no upload until it passes (Git-FED Dec 13, 2026, video 86dGFmdwVg4 silent intro).
- Banned, never use: Vine Boom, record scratch, thud, bruh, Pokemon sounds, YouTube Popular Pack. Only sounds he gave me. (The old "man what" recreation was banned and deleted Nov 27, 2026. The NEW Man What he gave Dec 4, 2026, slowed to 0.65x, is an approved sound now, do not confuse the two.)
- Silence out first. Bad words cut and replaced with the dolphin, subtitle keeps the word. Sneezes, sniffles, nose noises out. Not coughs, not throat clearing. Moderator talk cut ONLY when Git-FED asks saying Muse3, only on his Muse3 cue, otherwise keep it. Bottom pop-up subtitles on everything. His voice never gets effects, optimization only.
- AI summary card on screen summarizes. The spoken TTS is Muse's opinion on the video (Dec 12, 2026), with the same new Dec 15 Muse3 avatar, image called Super Muse 3, name Muse3, bottom-left (272px tall) fading in/out and a black/gold chat bubble showing the words phrase by phrase. No zoom on the card. TTS TRUE/FALSE TRUSTWORTHY SCORE (Git-FED Dec 15, 2026): the TTS opinion card shows the true statements number and the false statements number, and the score difference is the trustworthy score: trustworthy score = true statements minus false statements.
- Ad is the Dec 12, 2026 Self-Hosted-Git-Site commercial, fedpromptly.com/social, made with Meta AI, 10 seconds, fade in and out. He provides new ads when he wants. Template Vault is retired.
- Approval: edit list first, he approves before any build. No approval, no video.
- Finished videos go in Drive "100% edited" only, in a new folder for every batch, never attached in chat. Originals are never touched.

**Workflow 2 (Shorts):** Portrait 1080x1920, under 3 minutes. Silence out, bad words cut, no sound effects, no voice effects. Summary card and ad on every one, as long as it still fits under 3 minutes. They go in "shorts 100%".

**Status / notes:**
- UNRESOLVED — needs Git-FED's call: live chat (Bot Chat) placement in the order. He said it does NOT go at the end and does NOT run over the whole video — it goes in the exact order of creation, and he has not told me where yet. The coordinates are set (header y=164, window y=250-718), the order position is not.
- YouFlow 1 set Nov 26, 2026, revised Nov 30, Dec 5, Dec 8, Dec 10, Dec 11, Dec 12 and Dec 13, 2026 (Dec 13: mandatory sound scan before upload).
- Library sounds from Nov 28 (Got EEM, Goat Scream, FAHHH, Disgusting, You What, Weirdo, Subscribe Chime) stay in ~/workspace/video-editor/sfx-his-only/ but are not in this flow per the Nov 30 merge, which says 2 sounds only.

## EXTRA DETAILS

- Every video is built around one topic only, because a short video about two random topics makes no sense and cannot carry one clear thumbnail.
- The opening hook is black and white, lasts about thirteen seconds, zooms slowly from 1.0x to about 1.35x, carries bottom pop-up subtitles, and must land on actual speech rather than silence, so the builder refuses a mostly silent hook instead of shipping it.
- Silence is removed from the recording and is never created, because creating silence would undo the whole point of removing it.
- Bad words are cut and replaced with the Dolphin sound a little lower than Git-FED's voice while the subtitles keep the word, and moderator talk is cut only when Git-FED asks for it by saying Muse3.
- Every sound effect is measured against the other sounds and against Git-FED's voice, and any sound that plays above his voice fails, is lowered, and is measured again.
- The subscribe GIF plays at the start, the Fast Whoosh plays on the intro and the outro, and the subscribe chime always plays at its full length of 1.72 seconds and is never shortened.
- The subtitles are bottom pop-up subtitles in the bottom center, shown word by word with the current word in bright yellow, and they stay clear of the chat, the avatar, the cards, and the memes.
- The live chat has a transparent background, is full from the first frame, pops in at the bottom and scrolls up, never comes near the subtitles, and never appears on the hook or the intro.
- The avatar rule is the approved avatar-test-6 animation: Super Muse 3 avatar bigger bottom-right, very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still.
- Pop-up cards appear four times every two minutes in the original test style, with a bold filled icon, a thick border, huge text, and no animation, and they never compete with a meme on screen.
- Memes are an equal mix of meme clips and meme images at the same pop-up size in the center of the screen at 720x540, with no borders, no sound, and no fade, while Git-FED's voice keeps going underneath.
- A meme never overlaps another meme or anything else, never plays back to back with the last one, waits at least 7.5 seconds after the last meme ends, must play by 30 seconds, and triggers only on exact match words that mean exactly what the meme means.
- Nothing ends abruptly, so the main video fades at the end, the advertisement fades in and out, and the audio fades out over the final seconds instead of cutting to silence.
- The spoken summary is Muse's own opinion rather than a summary read aloud, and the card shows the true statements number and the false statements number, where the trustworthy score is the true number minus the false number.
- Git-FED's end card outro plays after the advertisement on every video and on every test video, because no test is complete without its outro.
- The finished video is listened to as a whole with the sound scanner, any silent stretch over two seconds fails, the level numbers are shown in the report, and Git-FED is shown the videos one by one with a titles file for every batch.
- Episode 01 and episode 02 are the redo priority with the approved avatar animation, because episode 01 previously had a still avatar, so episode 01 is redone too, and both episodes are finished and shown one by one before the rest of the videos.

## IMPORTANT DETAILS CANT FORGET
These are the details that must never be forgotten, written out in full sentences so the workflow can be followed exactly as Git-FED approved it.
- One topic per video, never blend topics.
- Hook: black and white, slow zoom across the full hook, bottom pop-up subtitles on the hook, hook must land on speech not silence, builder refuses a silent/mostly-silent hook, hook sound checked.
- Remove silence, NEVER create silence. Creating silence means the workflow was not followed.
- Dolphin a little lower than voice: bad words cut, Dolphin censor a little lower than Git-FED voice, never louder than his voice (builder VOL dolphin 0.82, about -26.4 LUFS, below voice about -25.84 LUFS integrated), subtitles keep the word.
- Cut moderator talk ONLY on Muse3 cue: cut only when Git-FED asks saying Muse3, otherwise keep it. No Muse3 cue = keep moderator talk.
- SOUND EFFECT OPTIMIZATION: ALL sounds measured against the other sounds and against Git-FED voice, no sound significantly higher than the other sounds, every sound effect the same volume as his voice or lower, never higher, never overtake his voice. Any sound above his voice = FAIL, lower it and measure again.
- Subscribe GIF at the start: his subsribe-youtube.gif, scale 600:-2, never subscribe-animated.gif.
- Whoosh and chime: intro and outro Fast Whoosh, subscribe chime full length 1.72s, never shortened.
- Subtitles: bottom pop-up subtitles, bottom center, word by word, current word bright yellow, earlier words white, clear of chat, avatar, cards and memes.
- Live chat: transparent background, panel full from the first frame, pop-in, never near subtitles, no live chat on hook or intro.
- Avatar, new and a little bigger, with very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still, no fast movements: use Muse3 avatar, image called Super Muse 3, name Muse3, ~/workspace/user/media_library/image/340d3eef-0e92-4236-9b9e-f277e22b0ce4.png (1254x1254 RGBA transparent), processed copy ~/workspace/video-editor/work/2026-12-15/avatar-main.png (298x300). Main avatar bottom right, no background, 300px tall (was 260, about 15% bigger), overlay y=855 on 1920x1080 so 75px (25%) sits below the bottom edge, next to and clear of the subtitles, with very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still, no fast movements, never a static flat avatar. Same Muse3 avatar (Super Muse 3), also with very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still, no fast movements, on the TTS opinion card bottom-left, 272px tall (was 232), overlay x=10 y=768, fading in/out with the speech, clear of the chat bubble. Never the old avatar again.
- Pop-up cards: 4 cards per 2 minutes, original test style, bold filled icon, thick border, huge text, key word colored to match the icon, each card its own color, NO animation, hard in and out, no fading, no sound, no competing cards while memes are on screen.
- Memes CENTER, bigger, final: equal meme clips and meme images (example 5 clips, 5 images), both same pop-up size CENTER screen, bigger 720x540 centered at x=600, y=230 on 1920x1080, clear of the subtitles, never touching or covering the subtitle line.
- Memes NO BORDERS: crop-fill, never pad; trim baked-in border bars first, then crop-fill. Double/triple check every meme frame (start, middle, end). A meme whose border cannot be fixed gets removed/replaced, never shipped with borders.
- Equal images and clips: equal amount of meme images and playable meme clips, both same pop-up size, neither counted as the other.
- Memes cannot overlap anything: one meme at a time only, never over each other, never back-to-back, never over a pop-up card, chat, avatar or subtitles, nothing overlapping ever, no competing pop-up cards (drop or retime cards so nothing competes with the memes).
- Meme timing 7.5-30: no meme in the first 7.5 seconds after the last meme ends (at least a 7.5-second clear gap); after that the chance of the next meme grows every second until it is guaranteed, and a meme must play by 30 seconds after the last meme ends (the first meme by 30 seconds after the main starts), at the exact trigger second chosen inside that window (a whole second, no fractions). Builder guard refuses overlapping, back-to-back, under-7.5-second-gap, and over-30-second-gap meme windows.
- Meme trigger exact match words: trigger only on exact match words, the meme meaning must exactly match the words Git-FED is saying at that exact second, lands on that word, never a loose or generic fit.
- Memes silent, no fade: NO SOUND, NO FADE in or out, hard in and out, voice keeps going.
- End fade: nothing abruptly ends, main end fade, ad fade in and out, audio fades out and video fades to black over the final seconds, no hard cuts to silence.
- TTS opinion, true/false trustworthy score, ad: spoken TTS is Muse's opinion (not a summary read aloud), card shows true statements number and false statements number, trustworthy score = true statements minus false statements, then "This video is brought to you by" and the ad, ad fades in and out.
- End card and outro on ALL tests: his end card video after the ad, never a black screen, FF Victory Fanfare fade, outro whoosh/chime; every test video includes the outro/end card, all tests follow the full workflow including outros, no shortcuts, no test without an outro.
- Listen whole video: sound scanner listens to the WHOLE finished video, silence scan plus levels at hook/intro/main/middle/end/summary/ad/end card, numbers in the report, any silent stretch over 2 seconds = FAIL, silent beginning = FAIL, no upload until pass.
- Listen again after any fix, with new numbers. No fix is done until the scanner passes again.
- Eyes plus sound watch: frames viewed AND sound measured, issues with timestamps, acceptable/not acceptable verdict. Looking at frames alone is not watching.
- Proof in every report: episode number, title, sound scan numbers, and Drive folder link. No proof shown = not done.
- Show Git-FED videos ONE BY ONE, no upload until pass.
- Titles with every batch: one good YouTube title per video in a TITLES file in the same Drive folder as the videos.
- Follow the workflow for ALL test videos, no shortcuts, full YouFlow 1 every time, outros included.
- Show the updated workflow every change: every workflow change, even the slightest, show Git-FED the entire updated workflow top to bottom without him asking.
- Episode 01 and episode 02 are the redo priority with the approved avatar animation, because episode 01 previously had a still avatar, so episode 01 is redone too, and both episodes are finished and shown one by one before the rest of the videos.

---

## 5. Video Workflow Revised

**Name:** Video Workflow Revised

**Purpose:** Run a video job fast with no dead time — so the 6-hour Nov 29 run never happens again.

**When to use it:** Any multi-episode video job from a long recording.

**Inputs:** His recording, uploaded to Drive. His upload IS the order — no edit list to approve, no stopping between steps.

**Steps:**
1. Download the recording from Drive. Byte-exact check. Drive original untouched.
2. Strip the silence (chunked strip, resumable). Write out the words (transcription). Split into episodes by topic, one topic each, 5-10 minutes, with summaries.
3. Copy the job scripts into the new dated dir: `build_episode.py`, `verify_episode.py`, `upload_episode.py`. Create a NEW Drive folder for this batch and point the upload script at it. Never reuse an old folder, and never upload into a folder that is trashed. Check the folder is live before the first upload.
4. Run the queue: `bash workflow/queue_run.sh <date>`. It runs build, check, upload per episode. Each episode goes in Drive the moment it passes. Never wait for all of them.
5. The watchdog and the 30-minute report run on their own from here.
6. When all episodes are in Drive, write the receipt (`output/<date>/RECEIPT.md`) and report in chat with the episode list and the full sound timeline for each video.
7. The workflow ends with creating the new folder: the job is not done until a NEW folder exists for the batch with every episode confirmed inside it.

**Outputs:** All episodes in a new Drive folder, receipt file, chat report with episode list and sound timelines.

**Rules:**
- 3-hour limit: from the moment he says go to everything in Drive.
- Progress report every 30 minutes in the video tab while work is running: how many made, how many passed the sound check, how many in Drive, what is stuck. Cron `video-work-progress-30m`.
- Save a copy of every finished video as I go. Delete the copy only when that video is finished and confirmed in Drive.
- 5 workers per job, each with their own episodes. No single coordinator holding the whole job.
- Watchdog every 30 minutes (cron `video-build-watchdog-30m`): saves checkpoint copies of finished-but-unuploaded episodes, and restarts the build if the queue is not running and work is unfinished. The queue is lock-guarded, max 3 at a time.
- If anything is stuck more than 10 minutes, kill it and switch methods instead of sitting on it. Never sit silent.
- A missing dolphin is a safety fail: never upload an episode with a missing dolphin. Never lower a bar to force a pass.
- Never decode a full-length file into /tmp (512MB tmpfs). Never run more than 3 heavy sound checks at once.

**Status / notes:** Set Nov 30, 2026 ~07:01 EST. Full doc: `~/workspace/video-editor/workflow/WORKFLOW.md`. Scripts: `workflow/queue_run.sh`, `workflow/watchdog.sh`.

---

## 6. Archive-Space Workflow

**Name:** Archive-Space Workflow

**Purpose:** When a space is done, store it in a GitHub repo, then delete the space.

**When to use it:** Archiving a finished space.

**Inputs:** The space slug, and the target repo (his call, or the project's own repo).

**Steps:**
1. Export the space (`artifact.export` on the space slug). One self-contained HTML file with assets inlined. Record its byte size and SHA-256.
2. Pick the target repo. Check it exists and get its main head SHA with the GitHub connector. Check the target paths are not already in the repo.
3. Split the file into 900,000-byte parts (`split -b 900000 -d`), because a single 7.5 MB push fails HTTP 413. Check the concatenated parts match the original SHA-256. Push each part with the GitHub connector snapshot push, one commit each, in order part00, part01, and so on. Record each commit SHA.
4. Push `SPACE-EXPORT-README.md` at the repo root with the reassembly command and the full SHA-256.
5. Verify before deleting anything: download every part back from `raw.githubusercontent.com`, concatenate, check the SHA-256 matches the original exactly. If it does not, stop, do not delete.
6. Delete the space (`artifact.delete`, kind `web_static`). It is permanent.
7. Delete the local copies: the exported HTML, the split parts, the note dir, and any verify downloads. Keep only the sync record / this workflow doc.
8. Do NOT overwrite the repo's existing site (its index.html, pages/, assets/) unless he explicitly says replace it. Store the space as new files.

**Outputs:** The space archived in the repo as numbered parts plus the README, space deleted, local copies deleted.

**Rules:**
- 10-minute max wait on any task, then check status, kill the stuck task, switch route, retry another way, or tell him. Never wait silently for an hour.
- No questions when he says just do it. Do the push, verify, delete, report done.
- GitHub is zero writes normally; an archive order from him in the moment is the explicit override for that one archive.

**Status / notes:** Full doc: `~/workspace/archive-workflow/ARCHIVE-SPACE-WORKFLOW.md`. First proven use: Muse AI Manga space v13, Nov 28, 2026 ~18:54 EST, into Git-FED/MuseAi-Manga-Reader, 9 parts, SHA-256 0496309025fe5e4e9d0afc91b39e71925c0a0254c4f05e9149e3ec1cf5502f00.

---

## 7. Project Workflow (Project Levels)

**Name:** Project Workflow (Project Levels)

**Purpose:** Match how a project is built to how serious and how long-lived it is.

**When to use it:** Starting any new project — pick the level first, then build at that level.

**Inputs:** The idea, and how serious and long-lived it is.

**Steps (the 7-level ladder, pick ONE level):**
1. **.md file** — quick side idea, not serious whatsoever, just a note.
2. **HTML** — quick project you want to see, for reference only.
3. **Space with NO back end** — live and shared, no saving, login, or data, just a space.
4. **Space with the back end** — saves data or does real work in the background, no repository yet, no apps.
5. **Space with a back end AND a repository, but NO applications** — the real project level: back-ended space plus back-ended HTML copy plus repository.
6. **Space with a back end, with a repository, WITH applications** — the long-term level: everything in 5 plus an APK, a desktop app, and anything else.
7. **All the above** — everything from 1-6 together.

**Outputs:** The project built at the level picked — a note, an HTML file, a space, a back-ended space, a repo, apps, or all of it.

**Rules:**
- Match the level to how serious and how long-lived it is.
- Do not jump a level up unless it needs what that level adds.
- He only wants a back-ended space for serious projects.
- Images: NotebookLM is where he gets most of his images from.

**Status / notes:** Set Nov 30, 2026.


## Immediate workflow order Dec 15 2026
Never remove anything from workflow. No workers, main agent does work. Every workflow change updates cache fingerprint and clears prebuilt caches. Progress doing ETA next task, reports cannot be same.

## Workflow v.2.0, edit 11, Dec 16 2026
Workflow v.2.0, edit 11 is shit is not a curse word to be censored.
Full workflow in immediate order with nothing else removed:
1. Never remove anything from the workflow except by your direct order.
2. Number each new workflow edit starting now.
3. This is workflow v.2.0.
4. Every new workflow version replaces me, all workers, and prebuilt stuff to match the new workflow, only replace workers if needed, old workers okay if current videos do not need new workers, all workers replaced and updated at end of all workdays automatically.
5. Workers must follow the current version.
6. Every new workflow change updates cache fingerprint and clears prebuilt caches before building.
7. Keep cache in Google Drive.
8. Parallel builds.
9. Progress reports by me, only what I am doing, ETA, and next task, reports cannot be the same.
10. Two commercials alternating one per video, odd episodes commercial one Git site and even episodes commercial two It Speaks.
11. Avatar perspective fake horizontal flip sway, never stretches, very slow nonstop, speeds up slightly only when a sound effect plays.
12. Memes center bigger, no borders, equal images and clips, timing 7.5 to 30, silent, no fade, clear subtitles, nothing overlapping.
13. Hook zoom, subtitles, lands on speech not silence, builder refuses silent hook.
14. Remove silence, never create silence.
15. Bad words Dolphin, a little lower than your voice, shit is not censored.
16. Cut only when you ask saying Muse3.
17. SOUND EFFECT OPTIMIZATION: no sound significantly higher than others, none significantly higher than you, same volume as voice or lower, never overtake voice.
18. Subscribe GIF.
19. Whoosh, chime.
20. Subtitles.
21. Chat, cards.
22. End fade.
23. TTS opinion, true/false numbers, trustworthy score, ad.
24. End card outro, all tests include outros.
25. LISTEN CHECK whole video.
26. Listen again after fix.
27. Eyes plus sound.
28. PROOF number, title, sound numbers, Drive link.
29. Show you one by one.
30. Titles.

IMPORTANT DETAILS CANT FORGET
- Cache: every workflow change forces fresh rebuild, no old prebuilt episodes, cache saved in Google Drive.
- Shit is not a curse word to be censored, no Dolphin on shit in future builds.
