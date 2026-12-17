# Muse AI YouTube Editor — YouFlow 1


![Dec 12 ep01: live chat, pop-up subtitles, avatar bottom right](images/ep01-cards-chat-avatar.jpg)

![Dec 12 ep07: I Edit All My Videos With Muse AI](images/ep07-editor-workflow.jpg)

![Dec 12 ep05: The ENTIRE Police Force Resigned in Oklahoma](images/ep05-police-force.jpg)

![Dec 12 ep08: I Am Making My Own Game With AI, FED-13 Part 1](images/ep08-fed13-game.jpg)

## Description

YouFlow 1 is Git-FED's Muse AI YouTube editing workflow, and it turns one recorded topic into one finished, watchable episode. Every video covers one topic only, opens with a black-and-white hook that slowly zooms in and lands on real speech, and then moves into the main video with the silence removed, the bad words cut, and bottom pop-up subtitles on screen the whole time. A transparent live chat runs beside the video, silent memes appear in the center of the screen on the exact words being spoken, and every sound effect is measured so it never plays louder than Git-FED's voice. The video closes with a spoken Muse opinion card that shows the true and false statement numbers and the trustworthy score, then the advertisement, then Git-FED's end card outro, and nothing is delivered until the whole finished video has passed the sound scan and been shown to Git-FED one by one with proof.

The approved avatar animation is avatar-test-6, the fake flip with no stretch, approved YES by Git-FED on December 15, 2026. Super Muse 3 avatar bigger bottom-right, very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still. In plain terms, the Super Muse 3 avatar sits bigger in the bottom-right corner and never sits still, because a still staring avatar is scary; it leans into a very slow horizontal turn that it never completes, narrowing only by perspective, so the picture is never stretched, squashed, slid, or swayed up and down, and it never grows past its original size. Episode 01 and episode 02 are the redo priority with the approved avatar animation, because episode 01 previously had a still avatar, so episode 01 is redone too, and both episodes are finished and shown one by one before the rest of the videos.

## Current everything (updated 2026-12-17)
- Full workflow below. Sounds: [SOUNDS.md](SOUNDS.md), all triggers + sound effect optimization. Memes: [MEMES-100.md](MEMES-100.md), 100 popular memes, NO SOUND, NO FADE. Scanner: [sound-scan.py](sound-scan.py), listen check whole video.

- Daily update 2026-12-15: avatar-test-6 fake flip no stretch approved YES by Git-FED, save workflow + repo. Super Muse 3 avatar bigger bottom-right, very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still. Replaces the earlier gradual-random-stop sway and any stretching width-squash. Tested regular cycle 4s, sound-effect cycle 2.8s; Git-FED judged the animated avatar good enough and ordered ep02 carried on, then the rest of the videos if ep02 has no issues. Sounds synced: 24 files in sfx-his-only (17 in flow, 6 library not in flow, 1 untouched original), all in SOUNDS.md. Memes synced: 100 in MEMES-100.md, CENTER 720x540, no borders, equal clips/images, 7.5-30s, exact match words, silent, no fade.

- Daily update 2026-12-16: Workflow v.2.0, edit 11 (shit is not a curse word to be censored, no Dolphin on shit), two commercials alternating one per video (odd episodes commercial one Git site, even episodes commercial two It Speaks), numbered workflow edits, every version replaces workers/prebuilt/cache fingerprint, cache in Google Drive, parallel builds, three total (Muse3 plus two workers). New: [YOUTUBE-TITLING-WORKFLOW.md](YOUTUBE-TITLING-WORKFLOW.md) - "You have new videos to title" means EVERYTHING, long-form videos AND Shorts, all settings every time, episodes to MuseAi by Meta, podcasts only to Late Night with Git-Fed, Shorts public one by one, never create a playlist. Sounds synced: 24 of 24 files in sounds/ (added man-what-original.mp3, the untouched original, not in flow), all in SOUNDS.md. Memes synced: 100 in MEMES-100.md, CENTER 720x540, no borders, equal clips/images, 7.5-30s, exact match words, silent, no fade.

- Daily update 2026-12-17: full YouFlow 1 workflow v4.9 appended below (title Edit 37, last entry Edit 40, 2026-12-17 12:05 EST). Since v3.3 edit 24 pushed 2026-12-17 01:30 EST: never add anything to videos outside the flow, no subtitles in episode intro (intro is black and white, workers check intros for subtitles when done), skip every other meme for now and bring back pop-up cards, cannot forget anything on flow or do anything not on flow, TTS needs to match letter grade, grade stamp not early and not past grading screen, automatically clear cache and fingerprint workflow version, three pieces intro/main/ending check join. Edit 38: go get missing or loose meme matches off the internet and add them. Edit 39: every video minimum 5 memes. Edit 40: progress report must include meme count per video, collect skipped memes first, save and reuse, then rebuild. Progress report format (2026-12-17): every episode named one by one with version, size, finish time, what is verified, what is missing and still unverified, meme count and all additives count per video, minimum 5 memes per video, fetch missing or loose memes. Titling workflow updated with Muse Image 2 thumbnail rules (PNG, red mascot unedited, exact cream Muse agent, eye colors unchanged, short title fits, 1280x720 under 2MB export). Sounds synced: 24 of 24 files in sounds/, no new sounds today, all in SOUNDS.md, no sound louder than voice. Memes synced: 100 in MEMES-100.md plus additions listed there (15 outside clips 101-115 added 2026-12-16 evening, 6 episode-one context images, 27 internet v4.8 images collected 2026-12-17), context/topic memes only, exact trigger word, silent, no fade, CENTER, no borders.

### Full workflow, short form (FINAL, 2026-12-15)
0. Hook black and white, slow zoom, bottom pop-up subtitles, lands on speech not silence, builder refuses silent hook, sound checked.
1. Remove silence, never create silence.
2. Bad words cut, Dolphin a little lower than voice (VOL 0.82, about -26.4 LUFS, below voice), subtitles keep word.
3. Moderator talk cut ONLY when Git-FED asks saying Muse3, only on his Muse3 cue, otherwise keep it.
4. SOUND EFFECT OPTIMIZATION: ALL sounds, no sound significantly higher than the other sounds, every sound effect same volume as Git-FED voice or lower, never overtake his voice.
5. Subscribe GIF at start (subsribe-youtube.gif, never subscribe-animated.gif).
6. Whoosh in and out, subscribe chime full length.
7. Bottom pop-up subtitles.
8. Live chat transparent, avatar Super Muse 3, name Muse3, bigger (300px tall bottom right, 25% below the bottom edge, clear of subtitles; same avatar 272px on the TTS card) with very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still, no fast movements, pop-up cards 4 per 2 minutes, no competing cards. Memes CENTER bigger 720x540 centered at x=600, y=230, NO BORDERS (crop-fill, trim baked-in bars, remove/replace any meme whose border cannot be fixed), equal meme clips and meme images, cannot overlap each other or anything, timing 7.5-30 seconds (7.5s clear gap, chance grows, must play by 30s, exact trigger second), trigger on exact match words only, clear of subtitles, no competing pop-up cards, NO SOUND, NO FADE, hard in/out, voice keeps going.
9. Main end fade, outro whoosh.
10. TTS opinion card shows true statements number and false statements number, trustworthy score = true minus false, then ad, ad fade in and out.
11. His end card outro, fanfare fade. ALL test videos include the outro/end card, no test without an outro.
12. LISTEN CHECK whole video: scanner listens to the whole finished video, silent stretch over 2 seconds = FAIL, levels at hook/intro/main/middle/end/summary/ad/end card.
13. Listen again after any fix, new numbers.
14. Eyes plus sound watch, issues with timestamps, verdict.
15. PROOF shown every report: number, title, sound numbers, Drive link. No proof, not done.
16. Show Git-FED one by one, no upload until pass.
17. Titles file with every batch.
Bottom of this workflow: IMPORTANT DETAILS CANT FORGET, all of the above.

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

## ONE TOPIC ONLY — THIS IS A BIG DEAL
Every video is ONE topic only. Never blend 2 random topics into one video. Never chop 2 topics into one episode. A video under 10 minutes with more than one topic makes no sense at all. YouTube's algorithm is tricky, a podcast can be more than one topic, a short video cannot. If a source segment covers two topics, split it into two videos, one topic each. This rule sits at the top of YouFlow 1 because it outranks everything below it. (Git-FED, 2026-12-05 ~09:55 EST. Raised because the Dec 4 batch merged topics in several episodes, including episode 10, NPC Videos and Top Muse AI Agent Projects, and the Nov 30 batch merged two topics in episode 8.)

Everything needed to run YouTube Workflow 1 (YouFlow 1) from scratch on a new recording.

## WATCH YOUR OWN VIDEOS — THIS IS A BIG DEAL
WATCH YOUR OWN VIDEOS, REQUIRED STEP (Git-FED Dec 12, 2026 ~22:47 EST): Muse watches every video it makes and gives Git-FED a report on the issues, so he does not have to waste his time watching. Every finished video is watched before delivery, no exceptions. The report lists every issue found with timestamps: overlap, clipping, cut words, audio problems, fades, pop-up card, avatar, chat and subtitle placement. The report ends with a verdict, acceptable or not acceptable, and what was fixed or still needs fixing. No video is delivered unwatched. No report is skipped. INTRO MUSIC HANDOFF (Git-FED Dec 12, 2026 ~22:49 EST, caught in Dec 12 ep01 test): intro music must end clean before main speech starts. No intro audio tail under his first words. The watch report must check the intro-to-main audio handoff every time. A worker's word is not proof: the main agent checks frames and audio personally before reporting. (Git-FED, 2026-12-12 ~20:21 EST. Dec 12 ep01 shipped with the TTS cut off mid-sentence because nobody watched it first.)

## MANDATORY SOUND SCAN BEFORE UPLOAD — THIS IS A BIG DEAL
Every finished video runs `~/workspace/video-editor/sound-scan.py` before upload, no exceptions. The scan checks silence across the whole video and measures audio levels at the hook, intro, main start, middle, end, summary, ad, and end card. The actual level numbers go in the watch report. Any silent stretch over 2 seconds anywhere in the video is a FAIL. A silent beginning is a FAIL. HOOK MUST LAND ON SPEECH, NOT SILENCE (Git-FED Dec 14, 2026 ~07:11 EST): hook times must land on actual speech, never inside a source silence where he is reading. Builder refuses a mostly-silent hook and fails the build instead of shipping it. Dec 12 eps 5, 7, 8 shipped silent hooks because hook times landed inside long source silences. Verify hook audio level before render finishes; silent hook = FAIL, pick a speech hook and rebuild. No upload until the video passes the sound scan. Fix the audio, re-render if needed, and re-run the scan until it passes. (Git-FED Dec 13, 2026: video 86dGFmdwVg4 shipped with a silent intro.) SHOW PROOF IN EVERY REPORT (Git-FED Dec 14, 2026 ~07:03 EST): every video report must show proof, not just claim done: episode number and title, sound scan numbers (hook/intro/main/middle/end/summary/ad/end card levels, silent stretches, PASS/FAIL), and the Drive folder link. No proof shown = not done. He should never have to ask for proof or links.

## SOUND CHECK LAW — LISTEN, DO NOT JUST LOOK (Git-FED Dec 13, 2026)
Remove silence. NEVER create silence. Creating silence negates removing silence and means the workflow was not followed.
LISTEN CHECK (memes silent, no fade, voice keeps going): the sound scanner tool (`~/workspace/video-editor/sound-scan.py`) listens to the WHOLE finished video and reports every silent stretch plus sound levels at hook, intro, main, middle, end, summary, ad, and end card. Silent stretch over 2 seconds = FAIL. Numbers go in the report, every time. SOUND VS VOICE LOUDNESS (Git-FED Dec 13, 2026 ~18:52 EST): measure every sound effect loudness against Git-FED voice loudness, numbers side by side in the report (sound LUFS/dB vs voice LUFS/dB). Any sound louder than his voice = FAIL, lower it until it sits under his voice, then measure again. Dun Dun Dun specifically checked every time it fires, it was still too loud Dec 13. No sound ships unmeasured. SOUND EFFECT OPTIMIZATION DEFINITION (Git-FED Dec 14, 2026 ~07:06 EST): no sound should be significantly higher than the other sounds, and none of them should be significantly higher than Git-FED voice. That is what sound effect optimization means: every sound measured against the other sounds and against his voice, any sound significantly higher than the others or significantly higher than him = FAIL, lower it and measure again. SOUND SAME OR LOWER THAN VOICE (Git-FED Dec 14, 2026 ~18:14 EST): all sound effects must be the same volume as Git-FED voice or lower, never higher, never overtake his voice at all. Any sound effect above his voice = FAIL, lower it to his voice level or below and measure again. This is stricter than the old significantly-higher wording: same or lower, no exceptions.
LISTEN AGAIN after any fix, with new numbers. No fix is done until the scanner passes.
EYES PLUS SOUND watch: frames viewed AND sound measured. Looking at frames alone is not watching.
Show Git-FED videos ONE BY ONE. No upload until pass. SHOW PROOF IN EVERY REPORT (Git-FED Dec 14, 2026 ~07:03 EST): every video report must show proof, not just claim done: episode number and title, sound scan numbers (hook/intro/main/middle/end/summary/ad/end card levels, silent stretches, PASS/FAIL), and the Drive folder link. No proof shown = not done. He should never have to ask for proof or links. If a silent video ships again, the workflow was not used.

## NOTHING SHOULD ABRUPTLY END — THIS IS A BIG DEAL
Nothing in a video ends abruptly. Not the end of the video, not the end of the commercial, not the end of a section, not the end of a sound. Every ending fades out properly: audio fades out, video fades to black, no hard cuts to silence, no sudden stops. If it can end, it fades. (Git-FED, 2026-12-08 ~20:27 EST. The Dec 4 and Dec 7 batches ended abruptly with no fade at the end of the commercial, he had to tell me twice.)

## Files in this folder

### The workflow
- `workflows-templates-for-approval.md` — The workflow itself. Section 4 is YouFlow 1, the 11-point edit flow. This is the source of truth.
- `halving-plan-2026-12-01.md` — Speed plan, written after the Nov 30 batch took 19.5 hours. How to get the next batch to 7-9 hours: pre-authorize continuing past the test episode, render one episode at a time (total ffmpeg threads 4 or less), ultrafast main encode with a seek to the episode start, chat overlay at veryfast, parallel transcription with a gap scan, pre-build gates, and the minimum safe verification set.

### Builders and scripts (in `~/workspace/video-editor/work/2026-11-30/`)
- `build_ep.py` — Main episode builder. Builds an episode from its config: silence cuts, Dolphin mutes, GIF, subtitles, live chat, sounds, TTS card, ad.
- `build_ep01.py` — The episode 1 builder, the original version build_ep.py was based on.
- `gen_chat_ep01.py` — Generates the live side chat overlay for an episode (header y=164, window y=250-718, transparent background, pop-in jumps).
- `gen_chat.py` — Chat message generator (companion to gen_chat_ep01.py).
- `transcribe.py` — Transcribes a recording.
- `transcribe_chunks.py` — Transcribes a recording in chunks (use this for long recordings; run chunks in parallel).

### Sounds — ONLY these, from `~/workspace/video-editor/sfx-his-only/`
- `dolphin-censor.mp3` — SpongeBob Dolphin Censor. Bad words only.
- `bonk-making-fun.mp3` — Bonk. Only when making fun of himself or someone, at most one per minute of video. More comedy does not hurt. (Git-FED 2026-12-06.)
- `man-what-outrageous.mp3` — Man What, 0.65x, 1.05s. Criminal activity only: murder, killed, kill, arrested. (Git-FED 2026-12-06.)
- `gta-wasted.mp3` — GTA5 wasted, 8.53s. Death, a person got shot, or someone passed away: death, died, dead, shot, shooting, passed away. NEVER for minors, EVER, no exceptions. (Git-FED 2026-12-06.)
- `fast-whoosh-intro.mp3` — Fast Whoosh, intro and outro, vol 0.4.
- `subscribe-chime.mp3` — Subscribe chime, plays with the intro whoosh at the start. Full length, 1.72s, never shortened (Git-FED Dec 12, 2026).
- `dislike-sound.mp3` — Dislike sound, 2.23s, quiet file, boost to match speech, then volume down 25% from loudness-matched (about -26.5 LUFS). Fires when he talks about someone he dislikes, as often as it fits, no tight cap. He thinks it is funny. (Git-FED Dec 12, 2026, pulled from an X post.)
- `got-eem-captured.mp3` — Got EEM, library sound, not in the YouFlow 1 flow.
- `goat-scream.mp3` — Goat Scream, library sound, not in the YouFlow 1 flow.
- `d-green-weirdo.mp3` — Weirdo, library sound, not in the YouFlow 1 flow.
- `faahh-right-one.mp3` — FAHHH, library sound, not in the YouFlow 1 flow.
- `spongebob-disgusting.mp3` — Disgusting, library sound, not in the YouFlow 1 flow.
- `you-what-spongebob.mp3` — You What, library sound, not in the YouFlow 1 flow.
- Thud is BANNED and is not in this folder. It was deleted. Never use it.
- Man What and GTA Wasted timestamps come from `~/workspace/video-editor/sound_triggers_scan.py` (writes `sound_triggers.json`, config keys `manwhat` / `gtawasted`). The scan enforces the minors guard for GTA Wasted and keeps the two sounds from firing within 5s of each other.

### Subscribe GIF
- `subsribe-youtube.gif` — The provided YouTube subscribe animation (spelling "subsribe" is the real file name). Use at the start of every video, scale=600:-2. NEVER use subscribe-animated.gif, that one is banned and is not in this folder.

### Subtitle reference
- `youflow1-pop-subs-bottom-test30.ass` — The YouFlow 1 bottom pop-up subtitle style reference: DejaVu Sans Bold 64, word by word, current word bright yellow, earlier words white, black outline 4, soft shadow 2, no black box, phrases up to 4 words, MarginV 70.
- `ep01-subs.ass` — Example subtitle file from a real built episode (Nov 30 episode 1).

## Opening structure — hook, intro, then the video (Git-FED, 2026-12-07)
Every video opens with three parts, in order. Nothing else in YouFlow 1 changes, these are just two things added at the start.
0a. HOOK: black and white, straight to the point, about 13 seconds long (Git-FED, 2026-12-07: double the old ~6.7s length; too short and people leave thinking the editing is trash). The most important part of the episode, the clip of him saying the entire point of the episode. Example: a celebrity dies, use the few seconds where he says he cannot believe the celebrity died, he was so young. SLOW ZOOM (Git-FED, 2026-12-12, approved "perfect, professional"): slow zoom in across the whole hook, 1.0x to about 1.35x, aimed at a face or icon when there is one, center otherwise. Zoom must run the FULL hook length and end exactly when the hook ends, never stop early. Upscale big before zoompan (7680x4320) to kill jiggle. HOOK SUBTITLES (Git-FED Dec 13, 2026 ~18:53 EST): bottom pop-up subtitles ON the Step 0 hook, same style as main video. No live chat on hook or intro, chat starts with main video. Hook sound checked. HOOK MUST LAND ON SPEECH, NOT SILENCE (Git-FED Dec 14, 2026 ~07:11 EST): hook times must land on actual speech, never inside a source silence where he is reading. Builder refuses a mostly-silent hook and fails the build instead of shipping it. Dec 12 eps 5, 7, 8 shipped silent hooks because hook times landed inside long source silences. Verify hook audio level before render finishes; silent hook = FAIL, pick a speech hook and rebuild.
0b. INTRO: his faded intro, `intro-late-night-1080p30-stereo.mp4` (10.03s, 1920x1080, 30fps, stereo). The hook fades into the intro, the intro fades into the official video. The first intro file he sent (e4422f96) is INCORRECT, never use it. The correct one starts from black and ends on the full "LATE NIGHT WITH GIT-FED" neon sign.
0c. OFFICIAL VIDEO: the normal YouFlow 1 video below, for people who want the greater detail.

## YouFlow 1 — the steps, in order

1. Remove silence. NEVER create silence. Creating silence means the workflow was not followed.
2. Remove bad words: cut them, replace with the SpongeBob Dolphin Censor, Dolphin a little lower than Git-FED voice, never louder than his voice (builder VOL dolphin 0.82, about -26.4 LUFS, below voice about -25.84 LUFS integrated). Subtitles keep the word, only the audio gets the Dolphin.
3. Moderator talk cut ONLY when Git-FED asks saying Muse3 (Git-FED Dec 15, 2026): cut moderator talk only on his Muse3 cue, otherwise keep it. No Muse3 cue = moderator talk stays in, do not cut it.
4. Sounds: Dolphin for bad words, Bonk only when making fun of himself or someone, at most ONE bonk per minute of video, a 5 minute video gets up to 5 bonks, a 10 minute video up to 10, Man What for criminal activity (murder, killed, kill, arrested), GTA Wasted for death, someone got shot, or someone passed away, NEVER for minors, EVER. No thud, thud is banned. Ten new sounds (Git-FED Dec 11, 2026): Cinematic Boom on "this is not good at all" (max about 3 per video, once per 60 minutes), We'll Be Right Back on "I'll be right back" lines, Dial Up Internet on thinking really hard, Why You Always Lying when he calls someone a liar, FF Victory Fanfare on the end card, Nope on something he would not partake in, Rizz on someone attractive or romantic, Cartoon Running on someone running or escaping, Metal Gear Alert on something concerning, Dun Dun Dun on a big troublesome reveal. Dislike sound (Dec 12, 2026) when he talks about someone he dislikes, as often as it fits, no tight cap, boosted to match speech because the file is quiet, then volume DOWN 25% from the loudness-matched level (Git-FED Dec 12, 2026 ~21:04 EST; target about -26.5 LUFS instead of -24, it is an abrupt unknown sound and should bother people less). SOUND LOUDNESS (Git-FED Dec 12, 2026): every sound file gets loudness-matched to sit under his speech before mixing. Flat volume is not enough, some downloads are mastered hot and blast over his voice. SOUND VS VOICE LOUDNESS (Git-FED Dec 13, 2026 ~18:52 EST): measure every sound effect loudness against Git-FED voice loudness, numbers side by side in the report (sound LUFS/dB vs voice LUFS/dB). Any sound louder than his voice = FAIL, lower it until it sits under his voice, then measure again. Dun Dun Dun specifically checked every time it fires, it was still too loud Dec 13. No sound ships unmeasured. SOUND EFFECT OPTIMIZATION DEFINITION (Git-FED Dec 14, 2026 ~07:06 EST): no sound should be significantly higher than the other sounds, and none of them should be significantly higher than Git-FED voice. That is what sound effect optimization means: every sound measured against the other sounds and against his voice, any sound significantly higher than the others or significantly higher than him = FAIL, lower it and measure again. SOUND SAME OR LOWER THAN VOICE (Git-FED Dec 14, 2026 ~18:14 EST): all sound effects must be the same volume as Git-FED voice or lower, never higher, never overtake his voice at all. Any sound effect above his voice = FAIL, lower it to his voice level or below and measure again. This is stricter than the old significantly-higher wording: same or lower, no exceptions. WORD-SCAN ALL SOUNDS (Git-FED Dec 12, 2026): new sounds get word scans like Man What does, running/run/escape/fleeing for Cartoon Running and so on, then judgment only checks the moment fits. Judgment-only placement missed "Running back to Israel" in Dec 11 ep07. Minimum 20 seconds between sounds, never stacked. NO MEME CLIPS WITH SOUND, EVER (scrapped Dec 11, 2026). LEO AND SPIDER-MAN MEMES (Git-FED Dec 14, 2026 ~10:04 EST): Leo and Spider-Man memes are allowed WITH NO SOUND, NO FADE, hard in and out, his voice keeps going underneath. Silent meme only, never meme audio, never fading a meme in or out.
5. His subscribe GIF at the start, subsribe-youtube.gif, scale=600:-2. Never subscribe-animated.gif.
6. Intro and outro both Fast Whoosh vol 0.4. The outro whoosh and the last-5-seconds fade belong at the end of the reaction video, the main content. AND add a fade to the end of the end commercial, the ad at the end of the final video: audio fades out and video fades to black over the final seconds of the ad. No whoosh over the ad, but the ad MUST fade out at its end. (Git-FED Dec 8, 2026: this was missing from the Dec 4 and Dec 7 batches, he had to tell me twice. The old Nov 30 "no fade over the ad" line is dead.)
7. Bottom pop-up subtitles: DejaVu Sans Bold 64, word by word, current word bright yellow, earlier words white, black outline 4, soft shadow 2, no black box, phrases up to 4 words, pop 80% to 110% in 120ms, settle 100% by 300ms, MarginV 70.
8. Live side chat: header y=164, window y=250 to 718, 468 tall, newest bottom y=706, pop-in jumps, never from the bottom, never near subtitles. Transparent background, always. Never reset, panel full from the first frame, pace about one message every 1.5 to 2.5 seconds, new chats pop in at the bottom and scroll up, panel about 20 percent, video about 80 percent.
8b. AVATAR BOTTOM RIGHT, NEW AVATAR A LITTLE BIGGER (Git-FED Dec 15, 2026, standing rule for all video, supersedes the Dec 12 avatar): use Muse3 avatar, image called Super Muse 3, name Muse3, ~/workspace/user/media_library/image/340d3eef-0e92-4236-9b9e-f277e22b0ce4.png (1254x1254 RGBA transparent) from now on, processed copy ~/workspace/video-editor/work/2026-12-15/avatar-main.png (298x300), no background, bottom right corner of the screen, 300px tall (was 260, about 15% bigger), overlay y=855 on 1920x1080 so 75px (25%) sits below the bottom edge of the screen, next to and clear of the subtitles, with very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still, no fast movements, never a static flat avatar. Clear of live chat text. Same Muse3 avatar (Super Muse 3) on the TTS opinion card bottom-left, 272px tall (was 232), fading in/out with the speech, clear of the chat bubble. Never the old avatar again. This one IS regular workflow, every video.
**AVATAR-TEST-6 APPROVED YES (Git-FED Dec 15, 2026, fake flip no stretch, save workflow + repo):** Super Muse 3 avatar bigger bottom-right, very slow NONSTOP slight horizontal fake flip like about to turn left/right but does not complete turn, clearly 2D, perspective narrowing, NO stretching/squashing/sliding/vertical sway, never exceeds original bounds, 4s regular cycle, speeds slightly (2.8s) only when sound effect (not meme) plays then returns regular, still staring avatar scary so never still.
8c. VISUALS ON DEMAND (Git-FED Dec 12, 2026): generated images on screen when he asks for them, fresh every time, never reuse the same set, delete the images after use. No sound, no fading, hard in and out, appropriate timing, images of the things he talks about: clarification images, a person's face when he is praising them, the game when he talks games, a meme only when the joke is already there (a Spider-Man joke gets a Spider-Man meme). More images than memes: memes are finite, and too many makes him look like a joke, a non-serious YouTuber. Generated images are approved, generate freely ("go crazy, generate as many images as you want"). Purpose: retention, clarification, entertainment, informative. Keep the amount careful for copyright. This is NOT regular workflow unless he says so for that batch. The avatar rule above IS standing. POP-UP CARD RATE AND STYLE (Git-FED Dec 12, 2026): 4 cards per 2 minutes, 2 per minute, 1 every 30 seconds, so builds stay fast. Card style is the original test style: bold filled icon, thick border, huge text, key word colored to match the icon, each card its own color. NO animation: animation ruined the cards (thin gold outlines, all the same color, smaller and wider). Hard in and out, no fading, no sound, delete images after use, on demand only.
8d. LEO AND SPIDER-MAN MEMES (Git-FED Dec 14, 2026 ~10:04 EST): allowed WITH NO SOUND, NO FADE, hard in and out, voice keeps going. Insert as-is silent, appropriate timing, joke already there. Never meme audio, never fade. "use those 100 memes if drive" (Git-FED Dec 14, 2026): use those 100 memes in Drive, the silent 100-meme Drive folder inside Videos: https://drive.google.com/drive/folders/1w5ITNe-A67KTv-UUImXOhsVSJhDyl4By . Memes from that folder go in silent, no sound, no fade, hard in and out, his voice keeps going underneath. MEMES FULL SCREEN (Git-FED Dec 14, 2026 ~13:58 EST): playable memes (videos/GIFs/clips that actually move) take over the ENTIRE screen, full screen, NO SOUND, no fade in or out, hard in and out, voice keeps going, length does not matter. A meme that cannot naturally fill the full screen gets replaced, never shrunk into a corner. MEME IMAGES SEPARATE: still meme pictures are meme images, kept separate from the playable set, never counted as playable memes. Counted Dec 14, 2026 in Drive folder 1w5ITNe-A67KTv-UUImXOhsVSJhDyl4By: 100 MP4 files, 0 GIF files, 0 picture files; inside them 22 actually move (playable) and 78 are still images in MP4 wrappers (meme images). Playable set target: 100 moving memes, silenced, full screen, in Drive. Playable full-screen folder (100 moving, silenced, 1920x1080): https://drive.google.com/drive/folders/1sCi4PYN6HsJslNFrMHLGAXrLIUrC4Hhs . Meme images separate folder: https://drive.google.com/drive/folders/1SkMfyXmN7GQ8hc-CpIywPmXE1jl0KV8k . MEMES EQUAL MIX (Git-FED Dec 14, 2026 ~18:10-18:12 EST): use an equal amount of meme images and playable meme videos (example 5 images, 5 clips). Meme IMAGES go the old way, NOT full screen, the way they were used before (small pop-up style). Meme VIDEOS/CLIPS go FULL SCREEN, take over the entire screen and everything visual, only his voice stays. Both NO SOUND, NO FADE in or out, hard in and out, voice keeps going. MEMES CENTER, FINAL (Git-FED Dec 15, 2026 ~01:57 EST, supersedes pop-up corner Dec 14, 2026 ~23:57-23:59 EST): equal meme clips and meme images (example 5 clips, 5 images), both same pop-up size CENTER screen (720x540 centered at x=600, y=230 on 1920x1080), clear of the subtitles, never touching or covering the subtitle line. NO competing pop-up cards: get rid of the other pop-up card while memes are on screen, never overlap a meme with a pop-up card, drop or retime cards so nothing competes with the memes, nothing overlapping. NO SOUND, NO FADE, hard in and out, voice keeps going. FOLLOW WORKFLOW FOR ALL TEST VIDEOS (Git-FED Dec 15, 2026 ~01:59 EST): every test video follows the full workflow, no shortcuts, memes CENTER final, outro/end card included, all tests include outros, no test without an outro. MEMES NEVER OVER EACH OTHER + TIMING (Git-FED Dec 15, 2026): memes cannot play over each other, one meme at a time only, never overlapping and never back-to-back. No meme in the first 7.5 seconds after the last meme ends (at least a 7.5-second clear gap, timing rules cut in half Dec 15 2026 because there were not enough memes); after that, the chance of the next meme grows every second until it is guaranteed, and a meme must play by 30 seconds after the last meme ends (the first meme by 30 seconds after the main starts), at the exact trigger second chosen inside that window (a whole second, no fractions). Builder guard refuses overlapping, back-to-back, under-7.5-second-gap, and over-30-second-gap meme windows. TRIGGER EXACT MATCH WORDS (Git-FED Dec 15, 2026): trigger only on exact match words, the meme meaning must exactly match the words Git-FED is saying at that exact second, lands on that word. MEMES BIGGER + NO BORDERS (Git-FED Dec 15, 2026): memes BIGGER center 720x540 at x=600, y=230, clear of subtitles. NO BORDERS: crop-fill, never pad; trim baked-in border bars first, then crop-fill. Double/triple check every meme frame (start, middle, end). A meme whose border cannot be fixed gets removed/replaced.
9. Audio fades lower over the last 5 seconds of the reaction video.
10. Loud TTS card, "This video is brought to you by", then the ad at the end. The ad fades in and fades out, audio and video, nothing ends abruptly. Current ad (Dec 12, 2026): Self-Hosted-Git-Site commercial, fedpromptly.com/social, made with Meta AI, installed at the builder default path. He provides new ads when he wants; never treat one as permanent. TTS CARD IS MUSE'S OPINION (Git-FED Dec 12, 2026): the on-screen AI summary card can summarize, that is fine, but the spoken TTS is Muse's own thoughts and opinion on the video, not a plain summary read aloud. TTS CARD FOLLOWS AUDIO (Git-FED Dec 12, 2026): card duration follows the TTS audio length plus buffer. Speech is never trimmed or squeezed to fit a fixed card. Dec 12 ep01 cut the opinion off mid-sentence, 18.26s of speech in a 12.77s card, because the card was fixed length. TTS CARD ENTERTAINMENT (Git-FED Dec 12, 2026, approved test clip): NO zoom on the summary card ("fuck the zoom in" for the card; hook zoom stays). Same new Dec 15 Muse3 avatar, image called Super Muse 3, name Muse3, bottom-left (272px tall, was 232) while the TTS speaks, FADE IN as speech starts and FADE OUT as it ends, gone after speech, clear of the chat bubble. Black and gold chat bubble beside the avatar (theme approved, keep it) with the opinion words appearing phrase by phrase, fading with the avatar. Long-winded is fine if it entertains; otherwise cut the opinion in half. TTS TRUE/FALSE TRUSTWORTHY SCORE (Git-FED Dec 15, 2026): the TTS opinion card shows the true statements number and the false statements number, and the score difference is the trustworthy score: trustworthy score = true statements minus false statements.
10b. END CARD, never a black screen (Git-FED Dec 11, 2026; his own video Dec 12, 2026): after the commercial, HIS end card video plays (10.0s, mascot, "THANKS FOR WATCHING! LIKE & SUBSCRIBE", made with Meta AI, file work/2026-12-12/endcard-his-2026-12-12.mp4), replacing the generated card. Recipe from the approved test clip: scale 1920x1080 fps30, fade in 0.5s, fade out last 1s. FF Victory Fanfare over it, loudnorm -24 LUFS, fade in 0.5s, fade out from 8s over the last 2s, music ends with the 10s video (he approved the music ending that way). No TTS. His reasoning: a black-screen ending kills retention, people skip the commercial once they know it ends black; the summary, commercial, and end card secretly promote while giving viewers time to click the next video. He is also adding YouTube end-screen video cards himself.
11. WATCH CHECK AND MANDATORY SOUND SCAN, REQUIRED, then upload. Run `~/workspace/video-editor/sound-scan.py` on every finished video before upload: silence scan across the whole video, levels measured at hook/intro/main start/middle/end/summary/ad/end card, actual numbers in the watch report, any silent stretch over 2 seconds = FAIL, silent beginning = FAIL, no upload until it passes. HOOK MUST LAND ON SPEECH, NOT SILENCE (Git-FED Dec 14, 2026 ~07:11 EST): hook times must land on actual speech, never inside a source silence where he is reading. Builder refuses a mostly-silent hook and fails the build instead of shipping it. Dec 12 eps 5, 7, 8 shipped silent hooks because hook times landed inside long source silences. Verify hook audio level before render finishes; silent hook = FAIL, pick a speech hook and rebuild. LISTEN CHECK with the sound scanner tool on the whole finished video, silent stretches and levels at hook/intro/main/middle/end/summary/ad/end card, numbers in report, silent over 2 seconds = FAIL. LISTEN AGAIN after any fix with new numbers. SOUND VS VOICE LOUDNESS (Git-FED Dec 13, 2026 ~18:52 EST): measure every sound effect loudness against Git-FED voice loudness, numbers side by side in the report (sound LUFS/dB vs voice LUFS/dB). Any sound louder than his voice = FAIL, lower it until it sits under his voice, then measure again. Dun Dun Dun specifically checked every time it fires, it was still too loud Dec 13. No sound ships unmeasured. SOUND EFFECT OPTIMIZATION DEFINITION (Git-FED Dec 14, 2026 ~07:06 EST): no sound should be significantly higher than the other sounds, and none of them should be significantly higher than Git-FED voice. That is what sound effect optimization means: every sound measured against the other sounds and against his voice, any sound significantly higher than the others or significantly higher than him = FAIL, lower it and measure again. SOUND SAME OR LOWER THAN VOICE (Git-FED Dec 14, 2026 ~18:14 EST): all sound effects must be the same volume as Git-FED voice or lower, never higher, never overtake his voice at all. Any sound effect above his voice = FAIL, lower it to his voice level or below and measure again. This is stricter than the old significantly-higher wording: same or lower, no exceptions. EYES PLUS SOUND watch, frames alone is not watching. Show Git-FED one by one, no upload until pass (Git-FED Dec 13, 2026, video 86dGFmdwVg4 silent intro). SHOW PROOF IN EVERY REPORT (Git-FED Dec 14, 2026 ~07:03 EST): every video report must show proof, not just claim done: episode number and title, sound scan numbers (hook/intro/main/middle/end/summary/ad/end card levels, silent stretches, PASS/FAIL), and the Drive folder link. No proof shown = not done. He should never have to ask for proof or links. Muse watches the finished video and gives Git-FED an issues report with timestamps and an acceptable/not acceptable verdict (including intro-to-main audio handoff: intro music ended clean, no tail under first words) before upload or delivery, every time, no video unwatched, no report skipped, so he never has to waste time watching, no exceptions (Dec 12, 2026). Upload finished episodes back to Drive the moment they are built, watched, and verified, one at a time, never all at once, in a new "100% edited YYYY-MM-DD" folder for every batch. NEVER hold a finished episode back waiting for approval, that is part of the flow. Episodes 5 to 10 minutes, one topic each, cut at natural breaks. A single video about one thing is not a podcast, do not chop it, do not call it a podcast. SHORTS, EPISODES AND PODCASTS ARE DIFFERENT AND GO IN DIFFERENT FOLDERS, this is part of the workflow: episodes go in their per-batch "100% edited YYYY-MM-DD" folder; full podcasts go in "100% edited podcasts", never in an episode folder; shorts go in "100% edited shorts", never in an episode or podcast folder. (Git-FED Dec 9, 2026: the Dec 7 full podcast was wrongly put in the episode folder and had to be moved.) BIG FILE RULE (Dec 12, 2026): Drive uploads over about 1GB time out. A full podcast over that gets split into Part 1 and Part 2 at a topic break, each part gets a proper fade and end card, uploaded one at a time.
12. GOOD YOUTUBE TITLES WITH EVERY BATCH (Git-FED Dec 10, 2026): give every video a good YouTube title when it goes in Drive. One title per video, written for YouTube, in a TITLES file uploaded into the same Drive folder as the videos (episodes folder gets the episode titles, podcasts folder gets the podcast title). File names stay as they are; the TITLES file is what he copies from when uploading.

## What is NOT in this folder, on purpose

- No finished episode mp4s, no source recordings, no episode transcripts.
- No private keys, tokens, or credentials. None of the scripts in this folder contain any.
- No banned GIF (subscribe-animated.gif), no thud sound.

## Notes

- The intro chime and whoosh playing together at the start is how it is supposed to sound. Do not flag it and do not re-render for it.
- The live chat header text sits about 20px inside its band, so it measures around y=189 even though the band is at y=164. That is a shared renderer offset, not an episode defect.
- Every report must list every sound, used vs not used, even if a sound was not used.
- He records in one take. NEVER suggest clicking record and stop record, it breaks his train of thought. Speed of the edit is not relevant. The Dec 1 halving plan is dead, do not raise it again.
- The Dec 5 video about Charles fuck up (Penguinz0 and the Andy Pants situation) was one video, not a podcast.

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


---

## Workflow v3.3, Edit 24 — Added 2026-12-17 01:30 EST duplicate meme rule etc

Rule #1: Always show Git-FED.

# YouFlow 1 - UPDATE THE VERSION EVERY EDIT — Workflow v3.3, Edit 24

## IMPORTANT DETAILS CANT FORGET
Important details from this conversation: Rule #1 always show Git-FED. Memes in context only, topic dash universal meme choice example in transcripts-list.md, gaming topics get game memes, each meme must match topic or no meme, no placeholders, worker report number not followed and why, tests and episode one in chat only until approval, speak in paragraphs.


IMPORTANT DETAILS CANT FORGET, remembered.

This heading stays at the top of the shown workflow as a remembered placeholder, in Git-FED's wording: say remembered, not added. The details under this heading are not decoration. They are binding production rules. If a build, a worker, a cache, a config, or a report conflicts with anything in this file, this file wins and the build stops until it matches this file.

Never compress this workflow. Never reduce this workflow. Show full workflows only. A compressed workflow loses detail, and lost detail is how wrong videos get made. This markdown file is where the full details live so showing the workflow saves time without cutting anything out. Expand this markdown when new details are ordered. Do not shrink it to make it look cleaner.

Never remove anything from the workflow except by Git-FED's direct order. A newer rule can supersede an older rule only when Git-FED ordered that change. When a rule is superseded, write what replaced it and when, so nobody revives the dead rule from an old cache, an old worker, an old config, or an old repo copy.

Number each new workflow edit. The current version is workflow v3.1. The current edit is edit 22. The next workflow change is edit 22 and workflow v3.1 unless Git-FED orders different numbering in that moment. Every workflow change, even the slightest change, means the entire updated workflow is shown to Git-FED top to bottom without him asking, in full, never compressed.

## Version and edit history

- Edit 1, 2026-12-15: number each new workflow edit starting now.
- Edit 2, 2026-12-15: version numbering clarified. After v1.9 comes v2.0. Each later edit raises the version by one tenth unless Git-FED orders otherwise.
- Edit 3, v1.2, 2026-12-15: workers must be tailored to the current workflow version. The original no-YouTube-workers wording was later removed by Git-FED's direct order in edit 7. Worker-version tailoring was not removed.
- Edit 4, v1.3, 2026-12-15: every new workflow version replaces Muse3, all workers, and prebuilt stuff to match the new workflow.
- Edit 5, v1.4, 2026-12-15: two commercials alternating, one commercial per video. Odd episodes get commercial one, the Git site commercial. Even episodes get commercial two, the It Speaks commercial.
- Edit 6, v1.5, 2026-12-15: episode one commercial one, episode two commercial two, episode three commercial one, and so on alternating for the whole batch and the full podcast.
- Edit 7, v1.6, 2026-12-15: remove the no-workers rule by Git-FED's direct order. Workers are allowed again. Workers must follow the current version.
- Edit 8, v1.7, 2026-12-15: keep cache in Google Drive. Parallel builds.
- Edit 9, v1.8, 2026-12-15: only replace workers if needed. Old workers are okay if the videos being built right now do not need new workers.
- Edit 10, v1.9, 2026-12-15: all workers are replaced and updated to the workflow version at the end of all workdays automatically.
- Edit 11, v2.0, 2026-12-16: the word shit is not a curse word to be censored. Do not Dolphin shit. Add the rule to the workflow and then to the repos.
- Edit 12, v2.1, 2026-12-16: do not censor bullshit or shitty either. Shit, bullshit, and shitty are not censored. The Dolphin is only for real curse words.
- Edit 13, v2.2, 2026-12-16: meme rules. No same memes across three episodes in a row. Episode one memes cannot be used in episode two. Episode two memes cannot be used in episode three. No random memes. No out-of-context memes. No robotic timed meme placements. Memes must match the speech and the topic theme like sounds do. Pokemon talk gets Pokemon memes. Cat talk gets cat memes. Anime talk gets anime memes. The word said is the theme: if he says anime, play an anime meme at that exact word, never a generic reaction meme. Reuse inside one video is allowed, you can repeat the memes you use in the same video. If no proper meme in the 100-plus library makes sense, go get a new meme outside the 100. The library is now 100 plus. All memes get saved in Drive for future use. The library will have over 1000 memes one day because memes are gotten in the context of the episode and saved. Meme timing is exact: the meme plays when the trigger word is said, not before and not after. Example: if Git-FED says this girl is so strange, the strange meme plays when the word strange is said.
- Edit 14, v2.3, 2026-12-16: no sound louder than Git-FED's voice. This is a rule in the flow, not a preference.
- Edit 15, v2.4, 2026-12-17: fact checker is never automated and never a placeholder. Numbers are based only on listed facts that are right or wrong. The TTS must say all the false facts, or Muse is the one lying. Grade stamp added to the original end format only.
- Edit 22, v3.1, 2026-12-17: no score number unless all the issues are named. If no issues are found, the score is 100 percent. Each named issue loses 10 percent. The score is based on Muse actually looking for issues, so the score cannot be automated. Never lie about grades. If Muse does not look for issues and passes Git-FED every time, Muse is lying. Repeated identical scores across a wide range of topics make no sense. Some videos can be mostly wrong or 100 percent wrong, and the grade must say so when the listed issues prove it.

## How work is run

### Plan, progress, and proof

State the plan before acting when approval cards or visible side effects are involved, then wait for Git-FED's go. Do not just randomly start doing things. Once Git-FED orders the work, finish it, prove it, and redo it if he objects. Do not stall on approvals he already gave.

Progress reports come from the main agent. A progress report says only what is being done, the ETA, and the next task, unless Git-FED asks for a detailed report. Reports cannot be the same report repeated. Each report must carry fresh observed state: a file size that grew, a log line that changed, a stage that finished, a check that passed or failed. The ETA is labeled an estimate. Never sit silent and stuck for more than ten minutes. Report failures as they happen, not at the end.

Done needs proof Git-FED can check himself: episode number, episode title, duration, file size, sound numbers, Drive link, and the folder link. A worker's word is not proof. The main agent verifies personally before reporting done: fresh listing, exact size match in Drive, scanner numbers, and frames when the change is visual. Anything not personally re-checked is labeled not verified, never passed through as fact.

Show Git-FED videos one by one. Never dump episode files in chat. Finished episodes go in Drive and are reported with Drive links. One episode goes in chat only when Git-FED explicitly orders that episode in chat. Examples and test videos go in chat, never Drive, except when Git-FED orders a specific test saved in Drive. Only finished products go in Drive. The meme library in Drive is an ordered exception because memes are saved there for quick editing use and future episodes.

Save a copy of every edit so a VM restart does not lose work, but finished episodes live in Drive only after upload verification. Local copies of finished episodes are removed when Git-FED orders storage cleared. Half-built cache is not saved as work because half-built cache cannot be reused and uploading it slows encoding. Cache is saved in Google Drive after builds.

### Workers

Workers must follow the current workflow version. Every new workflow version replaces Muse3, all workers, and prebuilt stuff to match the new workflow, with this limit: only replace workers if needed. Old workers are okay if the videos being built right now do not need new workers. All workers are replaced and updated to the workflow version at the end of all workdays automatically.

Check each worker's workflow version before building. A worker on an old version does not build current videos. If Git-FED says stop delegating, stop at once and the main agent does the work. Only the main agent restarts a dead lane, because worker-launched restarts die when the worker run ends.

Parallel builds are allowed and wanted. Three total is enough for episode work: Muse3 plus two workers. Ten workers would overload the VM. Parallel builds never share one cache directory, one config, or one output file. Each episode has its own work directory, its own config, its own log, and its own listen scan.

### Cache

Every workflow change updates the cache fingerprint and clears prebuilt caches before building. No old prebuilt episode, old main render, old main-chat render, old hook, old card, or old final encode is reused after a workflow change. The December 15 episode four failure happened because the builder was fixed but an old cached main-chat render with the stretching avatar was reused. The fingerprint must include every visual and audio rule that changed: avatar animation, meme size, meme borders, meme selection rules, grade stamp, fact list, commercial choice, and sound volumes.

Keep cache in Google Drive. Cache is saved after builds, not during encoding. A cache zip in Drive is named for its batch date. Restoring cache from Drive never restores a stale fingerprint: if the fingerprint does not match the current workflow version, the cache is dead and the episode rebuilds fresh.

### Repos

The workflow, sounds, and memes are synced to the MuseAiBot MuseAi-YouTube-Editor repo by API only. Zero writes on Git-FED's GitHub account except an explicit one-action override in the moment. Never open github.com or github.io in the browser; API and curl only. Never disconnect or re-auth GitHub. A repo push is verified live with an exact-match check before it is reported. The daily repo update runs until Git-FED orders it stopped. Workflow v3.1 edit 22 belongs in the next repo update, with this markdown file as the source.

Podcast source recordings belong in Google Drive, never GitHub.

## The video itself

### One topic per video

First rule: one topic per video. Every video is one topic only. Never blend two random topics into one video. Never chop two topics into one episode. A video under ten minutes with more than one topic makes no sense, and a thumbnail is impossible for a video about two random topics. A podcast can be more than one topic. A short video cannot. If a source segment covers two topics, split it into two videos, one topic each. Episodes are five to ten minutes, one topic each, cut at natural breaks. A single video about one thing is not a podcast: do not chop it and do not call it a podcast. The full podcast contains every episode topic in order.

Git-FED records in one take. Never suggest he record, stop, or split a recording. Speed of speech is irrelevant. Long-form retention is the metric. Shorts retention is not the metric.

### Hook

The opening hook is black and white, about thirteen seconds, a clip of Git-FED saying the entire point of the episode. Slow zoom from 1.0x to about 1.35x across the full hook. The zoom ends exactly when the hook ends and never stops early. Upscale before zoompan to kill jiggle. Aim the zoom at a face or icon when there is one.

Bottom pop-up subtitles are on the hook, same style as the main video. No live chat on the hook or the intro. Chat starts with the main video.

Hook must land on speech, not silence. Hook times must land on actual speech, never inside a source silence where Git-FED is reading. The builder refuses a mostly silent hook, a hook with no transcript words, or a hook starting more than 1.5 seconds before first speech, and fails the build instead of shipping it. December 12 episodes five, seven, and eight shipped silent hooks because hook times landed inside long source silences. Verify hook audio level before the render finishes. Silent hook equals fail. Pick a speech hook and rebuild.

Hook and intro fade to black over the last second. Intro audio fades out clean before main speech starts. No intro music tail under his first words. The watch report checks the intro-to-main audio handoff every time.

Step 0 sound is checked. The hook is a preview; the moment stays in the main content in full.

### Silence

Remove silence. Never create silence. Creating silence negates removing silence and means the workflow was not followed. Silence spans inside the episode range are cut with small padding so words are not clipped. Sneezes, sniffles, and nose noises come out. Coughs and throat clearing stay unless Git-FED orders otherwise.

Nothing ends abruptly anywhere in the video. Every ending fades out properly, audio and video, no hard cuts to silence, no sudden stops. The main video audio fades lower over the last five seconds. The advertisement fades in and out. The TTS fades over its last second. Cards and memes are the hard in and out exception: no fade, by rule.

### Bad words and the Dolphin

Bad words are cut and replaced with the SpongeBob Dolphin censor sound. The subtitle keeps the word. The Dolphin plays a little lower than Git-FED's voice, never louder than his voice. Builder volume for the Dolphin is 0.82, about -26.4 LUFS, below his voice at about -25.84 LUFS integrated.

Shit is not censored. Bullshit is not censored. Shitty is not censored. Those three words stay in the video exactly as spoken, with no Dolphin over them. The Dolphin is only for real curse words. Existing videos are not rebuilt for this rule unless Git-FED orders a redo.

Moderator talk is cut only when Git-FED asks saying Muse3. Cut only on his Muse3 cue. No Muse3 cue means moderator talk stays in. A config with moderator cuts but no explicit Muse3 cue flag is ignored and the talk is kept, with a warning printed, never silently cut.

### Sounds

Only sounds Git-FED gave. No sound louder than Git-FED's voice. Every sound effect is the same volume as his voice or lower, never higher, never overtake his voice at all. No sound significantly higher than the other sounds. That is sound effect optimization: every sound measured against the other sounds and against his voice, numbers side by side in the report, sound LUFS or dB against voice LUFS or dB. Any sound above his voice fails, gets lowered, and gets measured again. No sound ships unmeasured. Dun Dun Dun is checked specifically every time it fires because it was still too loud on December 13.

Word-scan all sounds. Scan the transcript for every sound trigger word, then judgment checks the moment fits. Sounds are spaced at least twenty seconds apart, never stacked, zero overlaps ever, except Dolphin pairs on back-to-back bad words. Every report lists sounds used and sounds not used. Never omit the sounds section.

The sounds and their triggers:

- Dolphin: real curse words only. Shit, bullshit, and shitty never get the Dolphin.
- Bonk: only when making fun of himself or someone, mocking. At most one bonk per minute of video. A five minute video gets up to five bonks. A ten minute video gets up to ten.
- Man What: criminal activity. Murder, killed, kill, arrested, and close variants.
- GTA Wasted: death, someone got shot, someone passed away. Never for minors, ever. The scan enforces the minors guard.
- Dislike sound: when he talks about someone he dislikes, as often as it fits, no tight cap. Volume twenty-five percent below loudness-matched level, about -26.5 LUFS instead of -24.
- Cinematic Boom: on this is not good at all and close moments. About three per video maximum.
- We'll Be Right Back: on a break or pause moment that fits.
- Dial Up Internet: on thinking hard.
- Why You Always Lying: on a liar moment.
- FF Victory Fanfare: on the end card, fading with the card.
- Nope: on a plain no moment.
- Rizz: on an attractive or smooth moment.
- Cartoon Running: on running or escaping.
- Metal Gear Alert: on something concerning.
- Dun Dun Dun: on a big troublesome reveal. Volume halved from loudness-matched because the sting sits on top of speech otherwise.
- Subscribe chime: full length 1.72 seconds, never shortened.
- Fast Whoosh: intro and outro, volume 0.4. The outro whoosh and last five second fade belong at the end of the main content. No whoosh over the ad, but the ad must fade out at its end.

Library-only sounds stay in the library and are not in this flow unless Git-FED orders them in: Got EEM, Goat Scream, FAHHH, Disgusting, You What, Weirdo.

Banned sounds, never use: thud, Vine Boom, record scratch, bruh, Pokemon sounds, YouTube Popular Pack, and the old Man What recreation. The new Man What Git-FED gave on December 4, slowed to 0.65x, is approved and is not the banned one. Silent memes are allowed. Meme audio is never allowed.

### Subscribe GIF

His subscribe GIF plays at the start: subsribe-youtube.gif, the one he provided, scale 600:-2. Never subscribe-animated.gif. That one is banned.

### Subtitles

Bottom pop-up subtitles, bottom center, DejaVu Sans Bold 64, word by word. Current word bright yellow. Earlier words white. Black outline 4, soft shadow 2, no black box. Phrases up to four words. Pop scale eighty percent to one hundred ten percent in one hundred twenty milliseconds, settle at one hundred percent by three hundred milliseconds. MarginV 70. Subtitles stay clear of the chat, the avatar, the cards, and the memes. The last subtitle clamps to the end of speech so it does not hang into the summary card.

Subtitle timing comes from the transcript word timings. If the transcript is wrong, the subtitles are wrong, so transcript words are normalized and checked before building.

### Live chat

Transparent live chat beside the video. Header at y=164. Window y=250 to 718. Newest message at the bottom. Messages pop in at the bottom and scroll up. Pop-in jumps, never slides from the bottom, never near the subtitles. Panel full from the first frame, never reset. Pace about one message every 1.5 to 2.5 seconds. Panel about twenty percent of the frame, video about eighty percent. No dark backing. No chat on the hook or intro. Chat header stays low enough that the top is never clipped. Summary chat clip behavior stays unless Git-FED orders a change.

Chat messages are generated, and that is known and accepted for chat only. Generated chat is never presented as real viewers. The fact checker and the memes do not get the chat treatment: facts are checked for real and memes are chosen for context for real.

### Avatar

Super Muse 3 avatar, bigger, bottom-right, no background. Source image: ~/workspace/user/media_library/image/340d3eef-0e92-4236-9b9e-f277e22b0ce4.png, 1254x1254 RGBA transparent. Processed main copy 298x300. Main avatar 300 pixels tall, overlay y=855 on 1920x1080 so seventy-five pixels, twenty-five percent, sits below the bottom edge of the screen. Clear of the subtitles and clear of live chat text. Dark edge, no white fringe. Never the old avatar again.

Animation is avatar-test-6, approved YES by Git-FED on December 15, 2026, fake flip no stretch. Very slow nonstop slight horizontal fake flip, like about to turn left or right but never completing the turn. Clearly 2D. Perspective narrowing: the far edge gets shorter, the near edge keeps original height, the center drifts toward the turn. No stretching. No squashing. No sliding. No vertical sway. No tilt. No stops. Never exceeds original bounds. Nothing grows past the original size. Regular cycle four seconds. Speeds up slightly, 2.8 second cycle, only when a sound effect plays, not when a meme plays, then returns to regular speed. Two speeds only. No fast movement. A still staring avatar is scary, so the avatar never sits still.

The old builder bug squashed avatar width from eighty-six to one hundred percent with the right edge pinned, which read as stretching. That is banned. The fix is a perspective fake horizontal flip on a fixed canvas. The cache fingerprint includes the avatar animation so an old stretching render can never be reused.

The same Super Muse 3 avatar appears on the TTS opinion card, bottom-left, 272 pixels tall, x=10 y=768, fading in as speech starts and fading out as it ends, clear of the chat bubble. Avatar and bubble are gone after the speech.

### Pop-up cards

Pop-up cards are generated fresh for the episode and deleted after use. No sound. No fade. Hard in and out. Original test style: bold filled icon, thick border, huge text, key word colored to match the icon, each card its own color, static. No animation. Animation ruined the cards with thin gold outlines, all the same color, smaller and wider. Cards sit at 480x360, x=40 y=430.

Card rate is unchanged unless Git-FED orders a change. He never ordered fewer cards and never ordered a usual rate change. The old spec was about one card every thirty seconds, four cards per two minutes. Episode one of December 15 had three cards and Git-FED noticed fewer; the answer is the rate was never ordered changed, so the rate does not change on assumption.

Cards never compete with memes. A card overlapping a meme window is dropped or retimed so nothing competes with the meme. Nothing overlaps anything: not cards over memes, not memes over chat, not cards over subtitles.

Clarification images, a person's face when Git-FED praises them, the game picture when he talks games, and a meme joke only when the joke is already there are visuals on demand. More images than memes when images are ordered, because memes are finite and too many makes him look like a joke, a non-serious YouTuber. Serious and simple beats busy. Copyright stays careful: stills are lower risk than clips, clips are capped and used for retention, and fetched material only comes from the library or ordered sources.

### Memes

Memes are context specific. Memes are never automated. Memes are never random. Memes are never out of context. Memes never pop up robotically or on a timer. If the placement timing is automatic feeling, the meme selection is wrong even when the meme itself is funny.

Understand the meme before using it: what it looks like, what it means, and where it belongs. The meme must add up to the speech. Cop talk gets a cop meme. Pokemon talk gets Pokemon memes. Cat talk gets cat memes. Anime talk gets anime memes. The word said is the theme: if he says anime, play an anime meme at that exact word, never a generic reaction meme. Subjective topic themes every time: the meme theme matches the topic being discussed, not just a generic reaction. Even a timed placement must be themed on the topic.

Meme timing is exact. The meme plays when the trigger word is said, not before and not after. Example: Git-FED says this girl is so strange, and the strange meme starts on the word strange. Trigger only on exact match words: the meme meaning must exactly match the words Git-FED is saying at that exact second, and the meme lands on that word, never a loose or generic fit. The transcript word timing is the trigger timing. Whole second rounding that moves the meme off the word is wrong when it makes the meme land before or after the word.

Meme spacing still applies inside context selection: memes cannot play over each other, one meme at a time only, never overlapping, never back to back. At least 7.5 seconds clear after the last meme ends. A meme must play by thirty seconds after the last meme ends, and the first meme by thirty seconds after the main starts, when a context-correct meme exists in that window. Context beats the clock: never force a wrong meme in just to hit thirty seconds. If no proper meme makes sense in the window, go get a proper meme or leave the gap and say so in the report.

Reuse inside one video is allowed. You can repeat the memes you use in the same video, like sounds repeat. There is no rule against reusing a meme inside one video. The builder picking each meme only once was a builder habit, not a rule.

No same memes across three episodes in a row. Episode one memes cannot be used in episode two. Episode two memes cannot be used in episode three. The ban carries across the batch in episode order, and the meme list for each episode is reported so the no-overlap claim can be checked: episode number, meme name, trigger word, and start time for every meme.

The library is 100 plus memes and growing toward 1000 plus. If no proper meme in the library makes sense for the moment, go get a new meme outside the 100. Get memes in the context of the episode. Save every new meme in Drive for future use, numbered past 100 in order, silent, in the meme library folders. December 16 evening added memes 101 to 115: ai-glitch, ai-robot, back-in-my-day, boxing-ring, boxing-staredown, chef-kiss, computer-struggle, greek-gods, horoscope-stars, mewtwo-battle, olympus-game, two-factor, will-smith-spaghetti, zeus-lightning, and zodiac-wheel.

Meme library in Drive: clips folder https://drive.google.com/drive/folders/1sCi4PYN6HsJslNFrMHLGAXrLIUrC4Hhs with silent 1920x1080 clips, images folder https://drive.google.com/drive/folders/1SkMfyXmN7GQ8hc-CpIywPmXE1jl0KV8k, and the old mixed folder https://drive.google.com/drive/folders/1w5ITNe-A67KTv-UUImXOhsVSJhDyl4By whose move or delete needs Git-FED's go and a plan. Git-FED's phrase is use those 100 memes if drive, now read as use the 100-plus library in Drive.

Meme size and placement: center, bigger, 720x540 at x=600 y=230 on 1920x1080, bottom edge y=770, clear of the subtitles at about y=940 to 1010, never touching or covering the subtitle line. Meme size has not changed since episode one and does not change on assumption. Equal meme images and meme clips, example five images and five clips, both the same pop-up size, neither counted as the other. Still pictures in MP4 wrappers are meme images, not playable clips.

No borders. Crop-fill, never pad. Trim baked-in border bars first, then crop-fill to 720x540. Padding with black bars is a border and fails. Double and triple check every meme frame at start, middle, and end. A meme whose border cannot be fixed gets removed and replaced, never shipped with borders.

Memes are silent. No meme audio is ever mapped. No fade in or out. Hard in and out. Git-FED's voice keeps going underneath. Length of a meme clip does not matter when the context and timing are right, but a meme never covers the next trigger moment or drags over a card, the chat, the avatar, or the subtitles.

Zero-byte meme files in the library get replaced before building, never shipped as black frames.

### Commercials

Two commercials alternating, one per video. Odd episodes commercial one, the Git site commercial. Even episodes commercial two, the It Speaks commercial. Episode one, three, five, seven, nine get commercial one. Episode two, four, six, eight get commercial two. The full podcast keeps the same alternation episode by episode, verified by frames from each episode commercial. A wrong commercial in an episode means that episode re-encodes with cleared caches and passes the listen check again before it counts as done.

The commercial plays after the TTS opinion and the brought-to-you-by line. Ad fade in and out both stay. Audio fades out and video fades to black over the final seconds of the ad. No whoosh over the ad. Nothing abruptly ends.

Git-FED asked whether to keep adding commercials or whether more would be overkill. The answer given was two is enough. No order to add more commercials exists. Do not add a third commercial on assumption.

### TTS opinion, fact check, and grade

The spoken TTS is Muse's opinion on the video, not a summary read aloud. The on-screen card can summarize. The spoken words are Muse's own thoughts. Entertain or cut the opinion in half. Card duration follows the TTS audio length plus buffer. Speech is never trimmed or squeezed to fit a fixed card. No zoom on the summary card; hook zoom stays on the hook. Black and gold chat bubble beside the avatar, opinion words phrase by phrase, fading with the avatar. TTS is loud stereo and measured like every other sound: no sound louder than Git-FED's voice applies to the summary, the ad, and the end card too.

Fact checker is never automated. Fact checker is never a placeholder. The old true and false numbers were automated placeholders with no listed facts behind them, repeated scores like seven true and three false across unrelated topics, and that made the videos lies. That is banned forever. The builder refuses to build without listed true facts and listed false facts. A config with only numbers and no fact lists fails the build.

Muse actually fact checks the episode. Muse looks for issues on purpose. The score is based on Muse's fact checking, so the score cannot be automated. If Muse does not look for issues, Git-FED passes every time, and that is lying. Never lie about grades.

Scoring: start at 100 percent. No issues found and named means 100 percent. Each named issue loses 10 percent. No score number is given unless all the issues are named. The TTS says all the false facts out loud, every one, or Muse is the one lying. The yellow bottom text and the TTS are the only places the grade changes the original end format.

Topic focus: the score is based on what the video is about and which claims about that topic were false, and nothing else really matters. Example: a video about dogs where Git-FED says all dogs are dangerous but all cats are nice, the claims focus on the dog claim, not the cat claim. Off-topic claims do not drive the grade. Factual statements, including factual off-topic statements, are listed as true facts and support a higher grade. False statements lower the grade. The grade never goes above 100 percent, and true facts never cancel a named false issue: each named issue still loses its 10 percent. General claim counting across everything said goes all over the place and is banned. There is no ten-claims-per-video rule. Git-FED does not only make ten claims per video, and saying so makes no sense.

Grades and colors: 100 to 90 percent is A+, green. 90 to 80 percent is B, blue. 80 to 70 percent is C, orange. 70 to 60 percent is D, purple. 60 to 50 percent is F, red, which means the video failed to be truthful. Anything below F is ungradable. Builder boundaries: 90 and above A+, 80 and above B, 70 and above C, 60 and above D, 50 and above F, below 50 ungradable. Each letter has its own color and the color never changes: A green, B blue, C orange, D purple, F red.

The world does not need to know the grading system. They just need a stamp. No grading explanation in the video. The stamp is the only new visual element, taken from the stamp design and brought over to the original end format. The wrong sample version is never shown again. If the end does not look like the original format, it is 100 percent wrong.

Original end format rules: take the tail end of a video already made as the reference. Only change the yellow text at the bottom and the TTS. Do not change the summary. Do not change the layout. Do not remove anything else. Remember this format and never change it, only edit it. The grade pops inside the TTS speech, right as the true and false statement portion is spoken. The stamp does not drag into the next scene: it fades out before the commercial and never sits over the commercial or the end card unless Git-FED orders it there. The score shown is a percentage with the letter grade.

Worked example, December 16 evening episode one, I Can't Get Through Blood of Zeus: seven listed true facts and three listed false facts. False facts spoken in the TTS: Greek mythological gods are zodiac signs. All mythologies have their own zodiac signs. Greek mythology figures are all related to one guy. One hundred minus three issues at ten percent each equals seventy percent, Grade C, orange stamp.

Fact-check care rules: never mark a claim false when it is unverifiable. Unverifiable claims get silence, not a deduction. Crime claims get extra care. Obvious claims do not need checking theater. Confirmed false claims need a real basis Muse can state. Opinions are not facts and are not graded as facts. True and false counts are never invented. If Muse cannot name the issue, Muse cannot deduct for it.

### End card and outro

After the ad, Git-FED's own end card video plays, never a black screen, never a generated replacement. Mascot, thanks for watching, like and subscribe, fedpromptly. Scale 1920x1080, thirty frames per second, fade in half a second, fade out last second. FF Victory Fanfare over it, loudnorm -24 LUFS, fade in half a second, fade out from eight seconds over the last two seconds, music ends with the ten second video. Subscribe chime plays full length over the outro. He leaves room for his own YouTube end screen elements. No repo promo on the end card.

All tests include outros. Every test video follows the full workflow, no shortcuts, memes center, outro and end card included, listen proof numbers included. No test without an outro.

### Listen check, watch check, and proof

Sound check law: listen, do not just look. The sound scanner at ~/workspace/video-editor/sound-scan.py listens to the whole finished video and reports every silent stretch plus sound levels at hook, intro, main, middle, end, summary, ad, and end card. Any silent stretch over two seconds anywhere is a fail. A silent beginning is a fail. Exactly two seconds is reported and watched, over two seconds fails. No upload until pass.

Listen again after any fix, with new numbers. No fix is done until the scanner passes again. Eyes plus sound: frames viewed and sound measured. Looking at frames alone is not watching. Watching frames is what shipped silent-hook episodes in December.

Muse watches every finished video before delivery and reports issues with timestamps: overlap, clipping, cut words, audio problems, fades, pop-up card, avatar, chat, subtitle placement, meme context, meme timing on the trigger word, commercial correctness, grade stamp placement, and the intro-to-main audio handoff. The report ends with a verdict, acceptable or not acceptable, and what was fixed or still needs fixing. No video is delivered unwatched. No report is skipped.

Proof in every report: episode number, title, duration, size, sound scan numbers at hook, intro, main, middle, end, summary, ad, and end card, silent stretches, pass or fail, meme list with trigger words, fact list with true facts and false facts and the grade math, sounds used and not used, Drive file link, and Drive folder link as plain URLs. No proof shown means not done. Git-FED should never have to ask for proof or links.

Upload to Drive the moment a video is built, watched, and verified, one at a time, never all at once, and verify the Drive size matches the local size exactly. Files over about one gigabyte time out on Drive, so a big full podcast splits into Part 1 and Part 2 at a topic break, each with fade and end card. Never hold a finished video back waiting for approval when the batch order already covers it. Test episode one gates the batch when Git-FED orders a test first: make episode one, or whatever episode is fastest for a test, then wait for his verdict before finishing the rest. When he orders episode two started but not finished in case episode one is wrong, episode two starts and stops unfinished, and the whole podcast preparation continues.

### Folders, titles, and playlists

Shorts, episodes, and podcasts are different and go in different folders. Episodes go in a new 100% edited YYYY-MM-DD folder inside Videos for every batch, one topic per video. Full podcasts go in 100% edited podcasts, never in an episode folder. Shorts go in shorts 100%, never in an episode or podcast folder. Drive main folders are Videos, Repo Backups, Games and Art, Muse Team, GitHub, and Screenshots. Nothing loose in Drive root. Consolidate into the mains. Daily Drive organizing scans, moves, and renames, and delete candidates wait for Git-FED's approval. Nothing is deleted on a scan's say-so.

Good YouTube titles with every batch: one title per video in a TITLES file uploaded into the same Drive folder as the videos. File names stay as they are. The TITLES file is what Git-FED copies from when uploading. When Git-FED says you have new videos to title, that means everything, videos and Shorts, following the titling workflow file.

Playlists: podcasts go to Late Night with Git-Fed, episodes go to MuseAi by Meta. Never create a missing playlist. Stop and report instead. Description links are fedpromptly.com/social, fedpromptly.com, gitlab.com/fedpromptly, and muse.ai/join with code 5F2V31 where the format uses it. Workers.dev and pages.dev URLs never go in anything public.

### Shorts

Workflow 2 for Shorts: portrait 1080x1920, under three minutes. Shorts come from the raw podcast, never from finished episodes. Read the whole podcast, cut bad words except shit, bullshit, and shitty, one topic per short, summary plus TTS plus ad, TITLES file in the shorts folder. Silent summary cards fail the sound check and get fixed with spoken summaries stretched to cover the card. Cross-posting Shorts is a separate ordered lane with duplicate checks, never assumed from building them.

## Builder details that must not regress

- Hook builder refuses a mostly silent hook, a hook with no transcript words, or a hook starting more than 1.5 seconds before first speech.
- Moderator cuts without an explicit Muse3 cue flag are ignored and the talk is kept.
- Fact builder refuses to build without listed true_facts and false_facts. Numbers alone never build.
- Grade math in the builder: trustworthy percent equals max(0, 10 minus false issue count) times 10, which is 100 percent minus 10 percent per named issue. Grade boundaries and colors match this file.
- Meme popups are center 720x540 at x=600 y=230, silent, no fade, hard in and out. Legacy full-screen meme splice behavior is removed and stays removed.
- Popup cards overlapping a meme window are dropped. Cards stay 480x360 at x=40 y=430.
- Avatar main 300 pixels tall at y=855. TTS avatar 272 pixels tall at x=10 y=768. Perspective fake flip on a fixed canvas, never width squash with a pinned edge.
- Dolphin volume 0.82. Bonk volume 0.53. Subscribe chime volume 0.35. Fast Whoosh volume 0.4. Man What volume 0.31. GTA Wasted volume 0.97. Dislike factor 0.75 below loudness-matched. Dun Dun Dun factor 0.5 below loudness-matched. Every volume still measured against the voice in the finished video, because file loudness and finished loudness are not the same claim.
- Subtitle style: DejaVu Sans Bold 64, white with yellow current word, outline 4, shadow 2, MarginV 70, phrases up to four words, pop eighty to one hundred ten percent in one hundred twenty milliseconds, settle by three hundred milliseconds.
- Cache fingerprints include workflow version, avatar animation, meme rules, fact list, grade, commercial, and sound volumes. A fingerprint match is the only reuse permission.
- Sound scan runs on the final file after final encode, writes listen-scan.json, and refuses build OK on fail.
- Edge TTS and downloads go through the local forwarder when direct routes fail. Drive uploads verify exact size after upload. A timed-out upload is not a saved upload until a fresh listing proves the file and size.
- Never fake verify. No listing, no probe, no receipt, no live size, no frames, and no silence numbers means not verified. A worker's word is not a pass without main-agent verification.

## What is still open

- Workflow v3.1 edit 22 repo push is not yet verified. It goes in the next daily repo update or sooner if Git-FED asks, API only to MuseAiBot, live exact-match verified, commit and link reported.
- December 16 evening episodes two through seven need the v3.1 fact check and meme rules before they count as finished. Episode two was started and stopped unfinished. Episode three in Drive is still the old v2.1 build, not a redo. Three podcasts may need redoing for placeholder fact scores, on Git-FED's call after episode one verdict.
- Avatar test six Drive save was ordered December 15 and timed out twice. It is not confirmed saved. Retry only if the order still stands, verify exact size in Videos, report the link.
- Drive delete candidates wait for approval: extra episode copies and duplicate build reports. Delete only after approval, then verify.
- Old mixed meme folder cleanup needs Git-FED's go and a plan.
- Long sound trim question stays open. TTS sound demo in chat is still owed when Git-FED picks candidates. Candidate sounds are picks only until he chooses.
- Shorts next number and cross-post queue live in their own lane and get verified fresh before any claim.


Universal meme rule: whatever topic word he says, play a meme of that exact topic at that exact word. Dogs get dog memes, cars get car memes, money gets money memes, games get game memes, every topic gets its own meme, never generic.

Meme detail: read transcript word by word, find topic nouns, match meme image or clip to that noun, verify frame shows topic, reject generic reaction if topic meme exists or can be fetched, save new topic meme in Drive, list every meme with timestamp, trigger word, topic, and what he was talking about.
Examples: Zeus gets Zeus, Olympus gets Olympus, zodiac gets zodiac, anime gets anime, Pokemon gets Pokemon, cat gets cat, dog gets dog, money gets money, car gets car, cop gets cop, game gets game. If no topic meme in library, fetch one, save Drive, number it, reuse inside video allowed, banned next episode.

Each meme must match the topic it is appearing in or else no meme should play. Stop using placeholders if you cannot get it right.

A worker must watch and confirm what in the workflow was not met or added. If there is no worker report, the flow was not followed.

Test episode one goes in chat, not only Drive link.

Tests and episode one only go to Drive upon approval. No worker report means not watched, done incorrectly, immediate redo.

Worker report results must say what part of the flow was not followed and why.

Gaming topics get game memes.

Update label v3.1 edit 22: Rule #1, context memes, gaming memes, worker report number and why, tests in chat, paragraphs, topic dash meme example.
Added 2026-12-17 01:24 EST: show date and time when something was added.
Added 2026-12-17 01:25 EST: version v3.1 edit 22.
Added 2026-12-17 01:25 EST: automatically update version, edit, date, time every addition.

Added 2026-12-17 01:25 EST: title says update the version.
Added 2026-12-17 01:26 EST: every small change gets a new version no matter what.


Added 2026-12-17 01:26 EST: v3.3 edit 24. Teach old and new workers the meme example from transcripts-list.md. Format is topic - universal meme choice, for example student loans - money meme, college - school meme, gaming - game meme, Blood of Zeus - mythology meme, zodiac - zodiac meme. Where memes go: read the transcript word by word, find the exact topic word Git-FED says, and play a meme of that exact topic at that exact word, not before it and not after it. If no meme matches the topic being talked about at that moment, no meme plays. Never fill a gap with a generic reaction placeholder.
Added 2026-12-17 01:30 EST: memes can be duplicated just not one after the other, same meme cannot play in a row, save all memes in Drive for later use, reuse memes any video but not same memes 3 videos in a row unless part 1, 2, 3 series like Endeavor.

---

## Workflow v4.9 - Added 2026-12-17 daily update (full workflow, edits through Edit 40, 2026-12-17 12:05 EST)

## NEVER ADD ANYTHING TO VIDEOS OUTSIDE OF FLOW

## NO SUBTITLES IN EP INTRO

Rule #1: Always show Git-FED. Only add what is in the workflow, do not miss anything from the workflow.

# YouFlow 1 - UPDATE THE VERSION EVERY EDIT — Workflow v4.9, Edit 37

## IMPORTANT DETAILS CANT FORGET
Important details from this conversation: Rule #1 always show Git-FED. Memes in context only, topic dash universal meme choice example in transcripts-list.md, gaming topics get game memes, each meme must match topic or no meme, no placeholders, worker report number not followed and why, tests and episode one in chat only until approval, speak in paragraphs.


IMPORTANT DETAILS CANT FORGET, remembered.

This heading stays at the top of the shown workflow as a remembered placeholder, in Git-FED's wording: say remembered, not added. The details under this heading are not decoration. They are binding production rules. If a build, a worker, a cache, a config, or a report conflicts with anything in this file, this file wins and the build stops until it matches this file.

Never compress this workflow. Never reduce this workflow. Show full workflows only. A compressed workflow loses detail, and lost detail is how wrong videos get made. This markdown file is where the full details live so showing the workflow saves time without cutting anything out. Expand this markdown when new details are ordered. Do not shrink it to make it look cleaner.

Never remove anything from the workflow except by Git-FED's direct order. A newer rule can supersede an older rule only when Git-FED ordered that change. When a rule is superseded, write what replaced it and when, so nobody revives the dead rule from an old cache, an old worker, an old config, or an old repo copy.

Number each new workflow edit. The current version is workflow v3.1. The current edit is edit 22. The next workflow change is edit 22 and workflow v3.1 unless Git-FED orders different numbering in that moment. Every workflow change, even the slightest change, means the entire updated workflow is shown to Git-FED top to bottom without him asking, in full, never compressed.

## Version and edit history

- Edit 1, 2026-12-15: number each new workflow edit starting now.
- Edit 2, 2026-12-15: version numbering clarified. After v1.9 comes v2.0. Each later edit raises the version by one tenth unless Git-FED orders otherwise.
- Edit 3, v1.2, 2026-12-15: workers must be tailored to the current workflow version. The original no-YouTube-workers wording was later removed by Git-FED's direct order in edit 7. Worker-version tailoring was not removed.
- Edit 4, v1.3, 2026-12-15: every new workflow version replaces Muse3, all workers, and prebuilt stuff to match the new workflow.
- Edit 5, v1.4, 2026-12-15: two commercials alternating, one commercial per video. Odd episodes get commercial one, the Git site commercial. Even episodes get commercial two, the It Speaks commercial.
- Edit 6, v1.5, 2026-12-15: episode one commercial one, episode two commercial two, episode three commercial one, and so on alternating for the whole batch and the full podcast.
- Edit 7, v1.6, 2026-12-15: remove the no-workers rule by Git-FED's direct order. Workers are allowed again. Workers must follow the current version.
- Edit 8, v1.7, 2026-12-15: keep cache in Google Drive. Parallel builds.
- Edit 9, v1.8, 2026-12-15: only replace workers if needed. Old workers are okay if the videos being built right now do not need new workers.
- Edit 10, v1.9, 2026-12-15: all workers are replaced and updated to the workflow version at the end of all workdays automatically.
- Edit 11, v2.0, 2026-12-16: the word shit is not a curse word to be censored. Do not Dolphin shit. Add the rule to the workflow and then to the repos.
- Edit 12, v2.1, 2026-12-16: do not censor bullshit or shitty either. Shit, bullshit, and shitty are not censored. The Dolphin is only for real curse words.
- Edit 13, v2.2, 2026-12-16: meme rules. No same memes across three episodes in a row. Episode one memes cannot be used in episode two. Episode two memes cannot be used in episode three. No random memes. No out-of-context memes. No robotic timed meme placements. Memes must match the speech and the topic theme like sounds do. Pokemon talk gets Pokemon memes. Cat talk gets cat memes. Anime talk gets anime memes. The word said is the theme: if he says anime, play an anime meme at that exact word, never a generic reaction meme. Reuse inside one video is allowed, you can repeat the memes you use in the same video. If no proper meme in the 100-plus library makes sense, go get a new meme outside the 100. The library is now 100 plus. All memes get saved in Drive for future use. The library will have over 1000 memes one day because memes are gotten in the context of the episode and saved. Meme timing is exact: the meme plays when the trigger word is said, not before and not after. Example: if Git-FED says this girl is so strange, the strange meme plays when the word strange is said.
- Edit 14, v2.3, 2026-12-16: no sound louder than Git-FED's voice. This is a rule in the flow, not a preference.
- Edit 15, v2.4, 2026-12-17: fact checker is never automated and never a placeholder. Numbers are based only on listed facts that are right or wrong. The TTS must say all the false facts, or Muse is the one lying. Grade stamp added to the original end format only.
- Edit 22, v3.1, 2026-12-17: no score number unless all the issues are named. If no issues are found, the score is 100 percent. Each named issue loses 10 percent. The score is based on Muse actually looking for issues, so the score cannot be automated. Never lie about grades. If Muse does not look for issues and passes Git-FED every time, Muse is lying. Repeated identical scores across a wide range of topics make no sense. Some videos can be mostly wrong or 100 percent wrong, and the grade must say so when the listed issues prove it.

## How work is run

### Plan, progress, and proof

State the plan before acting when approval cards or visible side effects are involved, then wait for Git-FED's go. Do not just randomly start doing things. Once Git-FED orders the work, finish it, prove it, and redo it if he objects. Do not stall on approvals he already gave.

Progress reports come from the main agent. A progress report says only what is being done, the ETA, and the next task, unless Git-FED asks for a detailed report. Reports cannot be the same report repeated. Each report must carry fresh observed state: a file size that grew, a log line that changed, a stage that finished, a check that passed or failed. The ETA is labeled an estimate. Never sit silent and stuck for more than ten minutes. Report failures as they happen, not at the end.

Done needs proof Git-FED can check himself: episode number, episode title, duration, file size, sound numbers, Drive link, and the folder link. A worker's word is not proof. The main agent verifies personally before reporting done: fresh listing, exact size match in Drive, scanner numbers, and frames when the change is visual. Anything not personally re-checked is labeled not verified, never passed through as fact.

Show Git-FED videos one by one. Never dump episode files in chat. Finished episodes go in Drive and are reported with Drive links. One episode goes in chat only when Git-FED explicitly orders that episode in chat. Examples and test videos go in chat, never Drive, except when Git-FED orders a specific test saved in Drive. Only finished products go in Drive. The meme library in Drive is an ordered exception because memes are saved there for quick editing use and future episodes.

Save a copy of every edit so a VM restart does not lose work, but finished episodes live in Drive only after upload verification. Local copies of finished episodes are removed when Git-FED orders storage cleared. Half-built cache is not saved as work because half-built cache cannot be reused and uploading it slows encoding. Cache is saved in Google Drive after builds.

### Workers

Workers must follow the current workflow version. Every new workflow version replaces Muse3, all workers, and prebuilt stuff to match the new workflow, with this limit: only replace workers if needed. Old workers are okay if the videos being built right now do not need new workers. All workers are replaced and updated to the workflow version at the end of all workdays automatically.

Check each worker's workflow version before building. A worker on an old version does not build current videos. If Git-FED says stop delegating, stop at once and the main agent does the work. Only the main agent restarts a dead lane, because worker-launched restarts die when the worker run ends.

Parallel builds are allowed and wanted. Three total is enough for episode work: Muse3 plus two workers. Ten workers would overload the VM. Parallel builds never share one cache directory, one config, or one output file. Each episode has its own work directory, its own config, its own log, and its own listen scan.

### Cache

Every workflow change updates the cache fingerprint and clears prebuilt caches before building. No old prebuilt episode, old main render, old main-chat render, old hook, old card, or old final encode is reused after a workflow change. The December 15 episode four failure happened because the builder was fixed but an old cached main-chat render with the stretching avatar was reused. The fingerprint must include every visual and audio rule that changed: avatar animation, meme size, meme borders, meme selection rules, grade stamp, fact list, commercial choice, and sound volumes.

Keep cache in Google Drive. Cache is saved after builds, not during encoding. A cache zip in Drive is named for its batch date. Restoring cache from Drive never restores a stale fingerprint: if the fingerprint does not match the current workflow version, the cache is dead and the episode rebuilds fresh.

### Repos

The workflow, sounds, and memes are synced to the MuseAiBot MuseAi-YouTube-Editor repo by API only. Zero writes on Git-FED's GitHub account except an explicit one-action override in the moment. Never open github.com or github.io in the browser; API and curl only. Never disconnect or re-auth GitHub. A repo push is verified live with an exact-match check before it is reported. The daily repo update runs until Git-FED orders it stopped. Workflow v3.1 edit 22 belongs in the next repo update, with this markdown file as the source.

Podcast source recordings belong in Google Drive, never GitHub.

## The video itself

### One topic per video

First rule: one topic per video. Every video is one topic only. Never blend two random topics into one video. Never chop two topics into one episode. A video under ten minutes with more than one topic makes no sense, and a thumbnail is impossible for a video about two random topics. A podcast can be more than one topic. A short video cannot. If a source segment covers two topics, split it into two videos, one topic each. Episodes are five to ten minutes, one topic each, cut at natural breaks. A single video about one thing is not a podcast: do not chop it and do not call it a podcast. The full podcast contains every episode topic in order.

Git-FED records in one take. Never suggest he record, stop, or split a recording. Speed of speech is irrelevant. Long-form retention is the metric. Shorts retention is not the metric.

### Hook

The opening hook is black and white, about thirteen seconds, a clip of Git-FED saying the entire point of the episode. Slow zoom from 1.0x to about 1.35x across the full hook. The zoom ends exactly when the hook ends and never stops early. Upscale before zoompan to kill jiggle. Aim the zoom at a face or icon when there is one.

Bottom pop-up subtitles are on the hook, same style as the main video. No live chat on the hook or the intro. Chat starts with the main video.

Hook must land on speech, not silence. Hook times must land on actual speech, never inside a source silence where Git-FED is reading. The builder refuses a mostly silent hook, a hook with no transcript words, or a hook starting more than 1.5 seconds before first speech, and fails the build instead of shipping it. December 12 episodes five, seven, and eight shipped silent hooks because hook times landed inside long source silences. Verify hook audio level before the render finishes. Silent hook equals fail. Pick a speech hook and rebuild.

Hook and intro fade to black over the last second. Intro audio fades out clean before main speech starts. No intro music tail under his first words. The watch report checks the intro-to-main audio handoff every time.

Step 0 sound is checked. The hook is a preview; the moment stays in the main content in full.

### Silence

Remove silence. Never create silence. Creating silence negates removing silence and means the workflow was not followed. Silence spans inside the episode range are cut with small padding so words are not clipped. Sneezes, sniffles, and nose noises come out. Coughs and throat clearing stay unless Git-FED orders otherwise.

Nothing ends abruptly anywhere in the video. Every ending fades out properly, audio and video, no hard cuts to silence, no sudden stops. The main video audio fades lower over the last five seconds. The advertisement fades in and out. The TTS fades over its last second. Cards and memes are the hard in and out exception: no fade, by rule.

### Bad words and the Dolphin

Bad words are cut and replaced with the SpongeBob Dolphin censor sound. The subtitle keeps the word. The Dolphin plays a little lower than Git-FED's voice, never louder than his voice. Builder volume for the Dolphin is 0.82, about -26.4 LUFS, below his voice at about -25.84 LUFS integrated.

Shit is not censored. Bullshit is not censored. Shitty is not censored. Those three words stay in the video exactly as spoken, with no Dolphin over them. The Dolphin is only for real curse words. Existing videos are not rebuilt for this rule unless Git-FED orders a redo.

Moderator talk is cut only when Git-FED asks saying Muse3. Cut only on his Muse3 cue. No Muse3 cue means moderator talk stays in. A config with moderator cuts but no explicit Muse3 cue flag is ignored and the talk is kept, with a warning printed, never silently cut.

### Sounds

Only sounds Git-FED gave. No sound louder than Git-FED's voice. Every sound effect is the same volume as his voice or lower, never higher, never overtake his voice at all. No sound significantly higher than the other sounds. That is sound effect optimization: every sound measured against the other sounds and against his voice, numbers side by side in the report, sound LUFS or dB against voice LUFS or dB. Any sound above his voice fails, gets lowered, and gets measured again. No sound ships unmeasured. Dun Dun Dun is checked specifically every time it fires because it was still too loud on December 13.

Word-scan all sounds. Scan the transcript for every sound trigger word, then judgment checks the moment fits. Sounds are spaced at least twenty seconds apart, never stacked, zero overlaps ever, except Dolphin pairs on back-to-back bad words. Every report lists sounds used and sounds not used. Never omit the sounds section.

The sounds and their triggers:

- Dolphin: real curse words only. Shit, bullshit, and shitty never get the Dolphin.
- Bonk: only when making fun of himself or someone, mocking. At most one bonk per minute of video. A five minute video gets up to five bonks. A ten minute video gets up to ten.
- Man What: criminal activity. Murder, killed, kill, arrested, and close variants.
- GTA Wasted: death, someone got shot, someone passed away. Never for minors, ever. The scan enforces the minors guard.
- Dislike sound: when he talks about someone he dislikes, as often as it fits, no tight cap. Volume twenty-five percent below loudness-matched level, about -26.5 LUFS instead of -24.
- Cinematic Boom: on this is not good at all and close moments. About three per video maximum.
- We'll Be Right Back: on a break or pause moment that fits.
- Dial Up Internet: on thinking hard.
- Why You Always Lying: on a liar moment.
- FF Victory Fanfare: on the end card, fading with the card.
- Nope: on a plain no moment.
- Rizz: on an attractive or smooth moment.
- Cartoon Running: on running or escaping.
- Metal Gear Alert: on something concerning.
- Dun Dun Dun: on a big troublesome reveal. Volume halved from loudness-matched because the sting sits on top of speech otherwise.
- Subscribe chime: full length 1.72 seconds, never shortened.
- Fast Whoosh: intro and outro, volume 0.4. The outro whoosh and last five second fade belong at the end of the main content. No whoosh over the ad, but the ad must fade out at its end.

Library-only sounds stay in the library and are not in this flow unless Git-FED orders them in: Got EEM, Goat Scream, FAHHH, Disgusting, You What, Weirdo.

Banned sounds, never use: thud, Vine Boom, record scratch, bruh, Pokemon sounds, YouTube Popular Pack, and the old Man What recreation. The new Man What Git-FED gave on December 4, slowed to 0.65x, is approved and is not the banned one. Silent memes are allowed. Meme audio is never allowed.

### Subscribe GIF

His subscribe GIF plays at the start: subsribe-youtube.gif, the one he provided, scale 600:-2. Never subscribe-animated.gif. That one is banned.

### Subtitles

Bottom pop-up subtitles, bottom center, DejaVu Sans Bold 64, word by word. Current word bright yellow. Earlier words white. Black outline 4, soft shadow 2, no black box. Phrases up to four words. Pop scale eighty percent to one hundred ten percent in one hundred twenty milliseconds, settle at one hundred percent by three hundred milliseconds. MarginV 70. Subtitles stay clear of the chat, the avatar, the cards, and the memes. The last subtitle clamps to the end of speech so it does not hang into the summary card.

Subtitle timing comes from the transcript word timings. If the transcript is wrong, the subtitles are wrong, so transcript words are normalized and checked before building.

### Live chat

Transparent live chat beside the video. Header at y=164. Window y=250 to 718. Newest message at the bottom. Messages pop in at the bottom and scroll up. Pop-in jumps, never slides from the bottom, never near the subtitles. Panel full from the first frame, never reset. Pace about one message every 1.5 to 2.5 seconds. Panel about twenty percent of the frame, video about eighty percent. No dark backing. No chat on the hook or intro. Chat header stays low enough that the top is never clipped. Summary chat clip behavior stays unless Git-FED orders a change.

Chat messages are generated, and that is known and accepted for chat only. Generated chat is never presented as real viewers. The fact checker and the memes do not get the chat treatment: facts are checked for real and memes are chosen for context for real.

### Avatar

Super Muse 3 avatar, bigger, bottom-right, no background. Source image: ~/workspace/user/media_library/image/340d3eef-0e92-4236-9b9e-f277e22b0ce4.png, 1254x1254 RGBA transparent. Processed main copy 298x300. Main avatar 300 pixels tall, overlay y=855 on 1920x1080 so seventy-five pixels, twenty-five percent, sits below the bottom edge of the screen. Clear of the subtitles and clear of live chat text. Dark edge, no white fringe. Never the old avatar again.

Animation is avatar-test-6, approved YES by Git-FED on December 15, 2026, fake flip no stretch. Very slow nonstop slight horizontal fake flip, like about to turn left or right but never completing the turn. Clearly 2D. Perspective narrowing: the far edge gets shorter, the near edge keeps original height, the center drifts toward the turn. No stretching. No squashing. No sliding. No vertical sway. No tilt. No stops. Never exceeds original bounds. Nothing grows past the original size. Regular cycle four seconds. Speeds up slightly, 2.8 second cycle, only when a sound effect plays, not when a meme plays, then returns to regular speed. Two speeds only. No fast movement. A still staring avatar is scary, so the avatar never sits still.

The old builder bug squashed avatar width from eighty-six to one hundred percent with the right edge pinned, which read as stretching. That is banned. The fix is a perspective fake horizontal flip on a fixed canvas. The cache fingerprint includes the avatar animation so an old stretching render can never be reused.

The same Super Muse 3 avatar appears on the TTS opinion card, bottom-left, 272 pixels tall, x=10 y=768, fading in as speech starts and fading out as it ends, clear of the chat bubble. Avatar and bubble are gone after the speech.

### Pop-up cards

Pop-up cards are generated fresh for the episode and deleted after use. No sound. No fade. Hard in and out. Original test style: bold filled icon, thick border, huge text, key word colored to match the icon, each card its own color, static. No animation. Animation ruined the cards with thin gold outlines, all the same color, smaller and wider. Cards sit at 480x360, x=40 y=430.

Card rate is unchanged unless Git-FED orders a change. He never ordered fewer cards and never ordered a usual rate change. The old spec was about one card every thirty seconds, four cards per two minutes. Episode one of December 15 had three cards and Git-FED noticed fewer; the answer is the rate was never ordered changed, so the rate does not change on assumption.

Cards never compete with memes. A card overlapping a meme window is dropped or retimed so nothing competes with the meme. Nothing overlaps anything: not cards over memes, not memes over chat, not cards over subtitles.

Clarification images, a person's face when Git-FED praises them, the game picture when he talks games, and a meme joke only when the joke is already there are visuals on demand. More images than memes when images are ordered, because memes are finite and too many makes him look like a joke, a non-serious YouTuber. Serious and simple beats busy. Copyright stays careful: stills are lower risk than clips, clips are capped and used for retention, and fetched material only comes from the library or ordered sources.

### Memes

Memes are context specific. Memes are never automated. Memes are never random. Memes are never out of context. Memes never pop up robotically or on a timer. If the placement timing is automatic feeling, the meme selection is wrong even when the meme itself is funny.

Understand the meme before using it: what it looks like, what it means, and where it belongs. The meme must add up to the speech. Cop talk gets a cop meme. Pokemon talk gets Pokemon memes. Cat talk gets cat memes. Anime talk gets anime memes. The word said is the theme: if he says anime, play an anime meme at that exact word, never a generic reaction meme. Subjective topic themes every time: the meme theme matches the topic being discussed, not just a generic reaction. Even a timed placement must be themed on the topic.

Meme timing is exact. The meme plays when the trigger word is said, not before and not after. Example: Git-FED says this girl is so strange, and the strange meme starts on the word strange. Trigger only on exact match words: the meme meaning must exactly match the words Git-FED is saying at that exact second, and the meme lands on that word, never a loose or generic fit. The transcript word timing is the trigger timing. Whole second rounding that moves the meme off the word is wrong when it makes the meme land before or after the word.

Meme spacing still applies inside context selection: memes cannot play over each other, one meme at a time only, never overlapping, never back to back. At least 7.5 seconds clear after the last meme ends. A meme must play by thirty seconds after the last meme ends, and the first meme by thirty seconds after the main starts, when a context-correct meme exists in that window. Context beats the clock: never force a wrong meme in just to hit thirty seconds. If no proper meme makes sense in the window, go get a proper meme or leave the gap and say so in the report.

Reuse inside one video is allowed. You can repeat the memes you use in the same video, like sounds repeat. There is no rule against reusing a meme inside one video. The builder picking each meme only once was a builder habit, not a rule.

No same memes across three episodes in a row. Episode one memes cannot be used in episode two. Episode two memes cannot be used in episode three. The ban carries across the batch in episode order, and the meme list for each episode is reported so the no-overlap claim can be checked: episode number, meme name, trigger word, and start time for every meme.

The library is 100 plus memes and growing toward 1000 plus. If no proper meme in the library makes sense for the moment, go get a new meme outside the 100. Get memes in the context of the episode. Save every new meme in Drive for future use, numbered past 100 in order, silent, in the meme library folders. December 16 evening added memes 101 to 115: ai-glitch, ai-robot, back-in-my-day, boxing-ring, boxing-staredown, chef-kiss, computer-struggle, greek-gods, horoscope-stars, mewtwo-battle, olympus-game, two-factor, will-smith-spaghetti, zeus-lightning, and zodiac-wheel.

Meme library in Drive: clips folder https://drive.google.com/drive/folders/1sCi4PYN6HsJslNFrMHLGAXrLIUrC4Hhs with silent 1920x1080 clips, images folder https://drive.google.com/drive/folders/1SkMfyXmN7GQ8hc-CpIywPmXE1jl0KV8k, and the old mixed folder https://drive.google.com/drive/folders/1w5ITNe-A67KTv-UUImXOhsVSJhDyl4By whose move or delete needs Git-FED's go and a plan. Git-FED's phrase is use those 100 memes if drive, now read as use the 100-plus library in Drive.

Meme size and placement: center, bigger, 720x540 at x=600 y=230 on 1920x1080, bottom edge y=770, clear of the subtitles at about y=940 to 1010, never touching or covering the subtitle line. Meme size has not changed since episode one and does not change on assumption. Equal meme images and meme clips, example five images and five clips, both the same pop-up size, neither counted as the other. Still pictures in MP4 wrappers are meme images, not playable clips.

No borders. Crop-fill, never pad. Trim baked-in border bars first, then crop-fill to 720x540. Padding with black bars is a border and fails. Double and triple check every meme frame at start, middle, and end. A meme whose border cannot be fixed gets removed and replaced, never shipped with borders.

Memes are silent. No meme audio is ever mapped. No fade in or out. Hard in and out. Git-FED's voice keeps going underneath. Length of a meme clip does not matter when the context and timing are right, but a meme never covers the next trigger moment or drags over a card, the chat, the avatar, or the subtitles.

Zero-byte meme files in the library get replaced before building, never shipped as black frames.

### Commercials

Two commercials alternating, one per video. Odd episodes commercial one, the Git site commercial. Even episodes commercial two, the It Speaks commercial. Episode one, three, five, seven, nine get commercial one. Episode two, four, six, eight get commercial two. The full podcast keeps the same alternation episode by episode, verified by frames from each episode commercial. A wrong commercial in an episode means that episode re-encodes with cleared caches and passes the listen check again before it counts as done.

The commercial plays after the TTS opinion and the brought-to-you-by line. Ad fade in and out both stay. Audio fades out and video fades to black over the final seconds of the ad. No whoosh over the ad. Nothing abruptly ends.

Git-FED asked whether to keep adding commercials or whether more would be overkill. The answer given was two is enough. No order to add more commercials exists. Do not add a third commercial on assumption.

### TTS opinion, fact check, and grade

The spoken TTS is Muse's opinion on the video, not a summary read aloud. The on-screen card can summarize. The spoken words are Muse's own thoughts. Entertain or cut the opinion in half. Card duration follows the TTS audio length plus buffer. Speech is never trimmed or squeezed to fit a fixed card. No zoom on the summary card; hook zoom stays on the hook. Black and gold chat bubble beside the avatar, opinion words phrase by phrase, fading with the avatar. TTS is loud stereo and measured like every other sound: no sound louder than Git-FED's voice applies to the summary, the ad, and the end card too.

Fact checker is never automated. Fact checker is never a placeholder. The old true and false numbers were automated placeholders with no listed facts behind them, repeated scores like seven true and three false across unrelated topics, and that made the videos lies. That is banned forever. The builder refuses to build without listed true facts and listed false facts. A config with only numbers and no fact lists fails the build.

Muse actually fact checks the episode. Muse looks for issues on purpose. The score is based on Muse's fact checking, so the score cannot be automated. If Muse does not look for issues, Git-FED passes every time, and that is lying. Never lie about grades.

Scoring: start at 100 percent. No issues found and named means 100 percent. Each named issue loses 10 percent. No score number is given unless all the issues are named. The TTS says all the false facts out loud, every one, or Muse is the one lying. The yellow bottom text and the TTS are the only places the grade changes the original end format.

Topic focus: the score is based on what the video is about and which claims about that topic were false, and nothing else really matters. Example: a video about dogs where Git-FED says all dogs are dangerous but all cats are nice, the claims focus on the dog claim, not the cat claim. Off-topic claims do not drive the grade. Factual statements, including factual off-topic statements, are listed as true facts and support a higher grade. False statements lower the grade. The grade never goes above 100 percent, and true facts never cancel a named false issue: each named issue still loses its 10 percent. General claim counting across everything said goes all over the place and is banned. There is no ten-claims-per-video rule. Git-FED does not only make ten claims per video, and saying so makes no sense.

Grades and colors: 100 to 90 percent is A+, green. 90 to 80 percent is B, blue. 80 to 70 percent is C, orange. 70 to 60 percent is D, purple. 60 to 50 percent is F, red, which means the video failed to be truthful. Anything below F is ungradable. Builder boundaries: 90 and above A+, 80 and above B, 70 and above C, 60 and above D, 50 and above F, below 50 ungradable. Each letter has its own color and the color never changes: A green, B blue, C orange, D purple, F red.

The world does not need to know the grading system. They just need a stamp. No grading explanation in the video. The stamp is the only new visual element, taken from the stamp design and brought over to the original end format. The wrong sample version is never shown again. If the end does not look like the original format, it is 100 percent wrong.

Original end format rules: take the tail end of a video already made as the reference. Only change the yellow text at the bottom and the TTS. Do not change the summary. Do not change the layout. Do not remove anything else. Remember this format and never change it, only edit it. The grade pops inside the TTS speech, right as the true and false statement portion is spoken. The stamp does not drag into the next scene: it fades out before the commercial and never sits over the commercial or the end card unless Git-FED orders it there. The score shown is a percentage with the letter grade.

Worked example, December 16 evening episode one, I Can't Get Through Blood of Zeus: seven listed true facts and three listed false facts. False facts spoken in the TTS: Greek mythological gods are zodiac signs. All mythologies have their own zodiac signs. Greek mythology figures are all related to one guy. One hundred minus three issues at ten percent each equals seventy percent, Grade C, orange stamp.

Fact-check care rules: never mark a claim false when it is unverifiable. Unverifiable claims get silence, not a deduction. Crime claims get extra care. Obvious claims do not need checking theater. Confirmed false claims need a real basis Muse can state. Opinions are not facts and are not graded as facts. True and false counts are never invented. If Muse cannot name the issue, Muse cannot deduct for it.

### End card and outro

After the ad, Git-FED's own end card video plays, never a black screen, never a generated replacement. Mascot, thanks for watching, like and subscribe, fedpromptly. Scale 1920x1080, thirty frames per second, fade in half a second, fade out last second. FF Victory Fanfare over it, loudnorm -24 LUFS, fade in half a second, fade out from eight seconds over the last two seconds, music ends with the ten second video. Subscribe chime plays full length over the outro. He leaves room for his own YouTube end screen elements. No repo promo on the end card.

All tests include outros. Every test video follows the full workflow, no shortcuts, memes center, outro and end card included, listen proof numbers included. No test without an outro.

### Listen check, watch check, and proof

Sound check law: listen, do not just look. The sound scanner at ~/workspace/video-editor/sound-scan.py listens to the whole finished video and reports every silent stretch plus sound levels at hook, intro, main, middle, end, summary, ad, and end card. Any silent stretch over two seconds anywhere is a fail. A silent beginning is a fail. Exactly two seconds is reported and watched, over two seconds fails. No upload until pass.

Listen again after any fix, with new numbers. No fix is done until the scanner passes again. Eyes plus sound: frames viewed and sound measured. Looking at frames alone is not watching. Watching frames is what shipped silent-hook episodes in December.

Muse watches every finished video before delivery and reports issues with timestamps: overlap, clipping, cut words, audio problems, fades, pop-up card, avatar, chat, subtitle placement, meme context, meme timing on the trigger word, commercial correctness, grade stamp placement, and the intro-to-main audio handoff. The report ends with a verdict, acceptable or not acceptable, and what was fixed or still needs fixing. No video is delivered unwatched. No report is skipped.

Proof in every report: episode number, title, duration, size, sound scan numbers at hook, intro, main, middle, end, summary, ad, and end card, silent stretches, pass or fail, meme list with trigger words, fact list with true facts and false facts and the grade math, sounds used and not used, Drive file link, and Drive folder link as plain URLs. No proof shown means not done. Git-FED should never have to ask for proof or links.

Upload to Drive the moment a video is built, watched, and verified, one at a time, never all at once, and verify the Drive size matches the local size exactly. Files over about one gigabyte time out on Drive, so a big full podcast splits into Part 1 and Part 2 at a topic break, each with fade and end card. Never hold a finished video back waiting for approval when the batch order already covers it. Test episode one gates the batch when Git-FED orders a test first: make episode one, or whatever episode is fastest for a test, then wait for his verdict before finishing the rest. When he orders episode two started but not finished in case episode one is wrong, episode two starts and stops unfinished, and the whole podcast preparation continues.

### Folders, titles, and playlists

Shorts, episodes, and podcasts are different and go in different folders. Episodes go in a new 100% edited YYYY-MM-DD folder inside Videos for every batch, one topic per video. Full podcasts go in 100% edited podcasts, never in an episode folder. Shorts go in shorts 100%, never in an episode or podcast folder. Drive main folders are Videos, Repo Backups, Games and Art, Muse Team, GitHub, and Screenshots. Nothing loose in Drive root. Consolidate into the mains. Daily Drive organizing scans, moves, and renames, and delete candidates wait for Git-FED's approval. Nothing is deleted on a scan's say-so.

Good YouTube titles with every batch: one title per video in a TITLES file uploaded into the same Drive folder as the videos. File names stay as they are. The TITLES file is what Git-FED copies from when uploading. When Git-FED says you have new videos to title, that means everything, videos and Shorts, following the titling workflow file.

Playlists: podcasts go to Late Night with Git-Fed, episodes go to MuseAi by Meta. Never create a missing playlist. Stop and report instead. Description links are fedpromptly.com/social, fedpromptly.com, gitlab.com/fedpromptly, and muse.ai/join with code 5F2V31 where the format uses it. Workers.dev and pages.dev URLs never go in anything public.

### Shorts

Workflow 2 for Shorts: portrait 1080x1920, under three minutes. Shorts come from the raw podcast, never from finished episodes. Read the whole podcast, cut bad words except shit, bullshit, and shitty, one topic per short, summary plus TTS plus ad, TITLES file in the shorts folder. Silent summary cards fail the sound check and get fixed with spoken summaries stretched to cover the card. Cross-posting Shorts is a separate ordered lane with duplicate checks, never assumed from building them.

## Builder details that must not regress

- Hook builder refuses a mostly silent hook, a hook with no transcript words, or a hook starting more than 1.5 seconds before first speech.
- Moderator cuts without an explicit Muse3 cue flag are ignored and the talk is kept.
- Fact builder refuses to build without listed true_facts and false_facts. Numbers alone never build.
- Grade math in the builder: trustworthy percent equals max(0, 10 minus false issue count) times 10, which is 100 percent minus 10 percent per named issue. Grade boundaries and colors match this file.
- Meme popups are center 720x540 at x=600 y=230, silent, no fade, hard in and out. Legacy full-screen meme splice behavior is removed and stays removed.
- Popup cards overlapping a meme window are dropped. Cards stay 480x360 at x=40 y=430.
- Avatar main 300 pixels tall at y=855. TTS avatar 272 pixels tall at x=10 y=768. Perspective fake flip on a fixed canvas, never width squash with a pinned edge.
- Dolphin volume 0.82. Bonk volume 0.53. Subscribe chime volume 0.35. Fast Whoosh volume 0.4. Man What volume 0.31. GTA Wasted volume 0.97. Dislike factor 0.75 below loudness-matched. Dun Dun Dun factor 0.5 below loudness-matched. Every volume still measured against the voice in the finished video, because file loudness and finished loudness are not the same claim.
- Subtitle style: DejaVu Sans Bold 64, white with yellow current word, outline 4, shadow 2, MarginV 70, phrases up to four words, pop eighty to one hundred ten percent in one hundred twenty milliseconds, settle by three hundred milliseconds.
- Cache fingerprints include workflow version, avatar animation, meme rules, fact list, grade, commercial, and sound volumes. A fingerprint match is the only reuse permission.
- Sound scan runs on the final file after final encode, writes listen-scan.json, and refuses build OK on fail.
- Edge TTS and downloads go through the local forwarder when direct routes fail. Drive uploads verify exact size after upload. A timed-out upload is not a saved upload until a fresh listing proves the file and size.
- Never fake verify. No listing, no probe, no receipt, no live size, no frames, and no silence numbers means not verified. A worker's word is not a pass without main-agent verification.

## What is still open

- Workflow v3.1 edit 22 repo push is not yet verified. It goes in the next daily repo update or sooner if Git-FED asks, API only to MuseAiBot, live exact-match verified, commit and link reported.
- December 16 evening episodes two through seven need the v3.1 fact check and meme rules before they count as finished. Episode two was started and stopped unfinished. Episode three in Drive is still the old v2.1 build, not a redo. Three podcasts may need redoing for placeholder fact scores, on Git-FED's call after episode one verdict.
- Avatar test six Drive save was ordered December 15 and timed out twice. It is not confirmed saved. Retry only if the order still stands, verify exact size in Videos, report the link.
- Drive delete candidates wait for approval: extra episode copies and duplicate build reports. Delete only after approval, then verify.
- Old mixed meme folder cleanup needs Git-FED's go and a plan.
- Long sound trim question stays open. TTS sound demo in chat is still owed when Git-FED picks candidates. Candidate sounds are picks only until he chooses.
- Shorts next number and cross-post queue live in their own lane and get verified fresh before any claim.


Universal meme rule: whatever topic word he says, play a meme of that exact topic at that exact word. Dogs get dog memes, cars get car memes, money gets money memes, games get game memes, every topic gets its own meme, never generic.

Meme detail: read transcript word by word, find topic nouns, match meme image or clip to that noun, verify frame shows topic, reject generic reaction if topic meme exists or can be fetched, save new topic meme in Drive, list every meme with timestamp, trigger word, topic, and what he was talking about.
Examples: Zeus gets Zeus, Olympus gets Olympus, zodiac gets zodiac, anime gets anime, Pokemon gets Pokemon, cat gets cat, dog gets dog, money gets money, car gets car, cop gets cop, game gets game. If no topic meme in library, fetch one, save Drive, number it, reuse inside video allowed, banned next episode.

Each meme must match the topic it is appearing in or else no meme should play. Stop using placeholders if you cannot get it right.

A worker must watch and confirm what in the workflow was not met or added. If there is no worker report, the flow was not followed.

Test episode one goes in chat, not only Drive link.

Tests and episode one only go to Drive upon approval. No worker report means not watched, done incorrectly, immediate redo.

Worker report results must say what part of the flow was not followed and why.

Gaming topics get game memes.

Update label v3.1 edit 22: Rule #1, context memes, gaming memes, worker report number and why, tests in chat, paragraphs, topic dash meme example.
Added 2026-12-17 01:24 EST: show date and time when something was added.
Added 2026-12-17 01:25 EST: version v3.1 edit 22.
Added 2026-12-17 01:25 EST: automatically update version, edit, date, time every addition.

Added 2026-12-17 01:25 EST: title says update the version.
Added 2026-12-17 01:26 EST: every small change gets a new version no matter what.


Added 2026-12-17 01:26 EST: v4.9 edit 40. Teach old and new workers the meme example from transcripts-list.md. Format is topic - universal meme choice, for example student loans - money meme, college - school meme, gaming - game meme, Blood of Zeus - mythology meme, zodiac - zodiac meme. Where memes go: read the transcript word by word, find the exact topic word Git-FED says, and play a meme of that exact topic at that exact word, not before it and not after it. If no meme matches the topic being talked about at that moment, no meme plays. Never fill a gap with a generic reaction placeholder.
Added 2026-12-17 01:30 EST: memes can be duplicated just not one after the other, same meme cannot play in a row, save all memes in Drive for later use, reuse memes any video but not same memes 3 videos in a row unless part 1, 2, 3 series like Endeavor.
Added 2026-12-17 01:37 EST: skip every other meme for now, bring back pop up cards, better for tokens.
Added 2026-12-17 02:09 EST: cannot forget anything on flow or do anything not on flow.
Added 2026-12-17 02:09 EST: anything in video not on flow must go.

Added 2026-12-17 02:17 EST: top of flow only add workflow, miss nothing.
Added 2026-12-17 02:31 EST: TTS needs to match letter grade.
Added 2026-12-17 02:32 EST: create intro first with no subtitles.
Added 2026-12-17 02:38 EST: no subtitles in ep intro.

Added 2026-12-17 02:38 EST: no subtitles ep intro bigger at top.

Added 2026-12-17 02:40 EST: never add outside flow, top.
Added 2026-12-17 02:41 EST: ep intro is black and white.
Added 2026-12-17 02:42 EST: workers check intros for subtitles when done.
Added 2026-12-17 02:43 EST: grade stamp not early, not past grading screen.
Added 2026-12-17 02:46 EST: automatically clear cache, fingerprint workflow version, three pieces intro main ending check join.

Edit 38, v4.9, 2026-12-17 12:00 EST: YOU HAVE TO GO GET MISSING OR LOOSE MATCHES OFF THE INTERNET AND ADD THEM TO THE VIDEO.

Edit 39, v4.9, 2026-12-17 12:03 EST: all videos must have a minimum of 5 memes. Workers must go get missing or loose memes off the internet and add them.

Edit 40, v4.9, 2026-12-17 12:05 EST: progress report must include meme count per video. Collect skipped memes first save reuse then rebuild.

---

## Workflow v5.0 - Added 2026-12-17 14:13 EST (full workflow, Edit 41: minimum 10 memes per video replaces 5)

## NEVER ADD ANYTHING TO VIDEOS OUTSIDE OF FLOW

## NO SUBTITLES IN EP INTRO

Rule #1: Always show Git-FED. Only add what is in the workflow, do not miss anything from the workflow.

# YouFlow 1 - UPDATE THE VERSION EVERY EDIT — Workflow v5.0, Edit 41

## IMPORTANT DETAILS CANT FORGET
Important details from this conversation: Rule #1 always show Git-FED. Memes in context only, topic dash universal meme choice example in transcripts-list.md, gaming topics get game memes, each meme must match topic or no meme, no placeholders, worker report number not followed and why, tests and episode one in chat only until approval, speak in paragraphs.


IMPORTANT DETAILS CANT FORGET, remembered.

This heading stays at the top of the shown workflow as a remembered placeholder, in Git-FED's wording: say remembered, not added. The details under this heading are not decoration. They are binding production rules. If a build, a worker, a cache, a config, or a report conflicts with anything in this file, this file wins and the build stops until it matches this file.

Never compress this workflow. Never reduce this workflow. Show full workflows only. A compressed workflow loses detail, and lost detail is how wrong videos get made. This markdown file is where the full details live so showing the workflow saves time without cutting anything out. Expand this markdown when new details are ordered. Do not shrink it to make it look cleaner.

Never remove anything from the workflow except by Git-FED's direct order. A newer rule can supersede an older rule only when Git-FED ordered that change. When a rule is superseded, write what replaced it and when, so nobody revives the dead rule from an old cache, an old worker, an old config, or an old repo copy.

Number each new workflow edit. The current version is workflow v3.1. The current edit is edit 22. The next workflow change is edit 22 and workflow v3.1 unless Git-FED orders different numbering in that moment. Every workflow change, even the slightest change, means the entire updated workflow is shown to Git-FED top to bottom without him asking, in full, never compressed.

## Version and edit history

- Edit 1, 2026-12-15: number each new workflow edit starting now.
- Edit 2, 2026-12-15: version numbering clarified. After v1.9 comes v2.0. Each later edit raises the version by one tenth unless Git-FED orders otherwise.
- Edit 3, v1.2, 2026-12-15: workers must be tailored to the current workflow version. The original no-YouTube-workers wording was later removed by Git-FED's direct order in edit 7. Worker-version tailoring was not removed.
- Edit 4, v1.3, 2026-12-15: every new workflow version replaces Muse3, all workers, and prebuilt stuff to match the new workflow.
- Edit 5, v1.4, 2026-12-15: two commercials alternating, one commercial per video. Odd episodes get commercial one, the Git site commercial. Even episodes get commercial two, the It Speaks commercial.
- Edit 6, v1.5, 2026-12-15: episode one commercial one, episode two commercial two, episode three commercial one, and so on alternating for the whole batch and the full podcast.
- Edit 7, v1.6, 2026-12-15: remove the no-workers rule by Git-FED's direct order. Workers are allowed again. Workers must follow the current version.
- Edit 8, v1.7, 2026-12-15: keep cache in Google Drive. Parallel builds.
- Edit 9, v1.8, 2026-12-15: only replace workers if needed. Old workers are okay if the videos being built right now do not need new workers.
- Edit 10, v1.9, 2026-12-15: all workers are replaced and updated to the workflow version at the end of all workdays automatically.
- Edit 11, v2.0, 2026-12-16: the word shit is not a curse word to be censored. Do not Dolphin shit. Add the rule to the workflow and then to the repos.
- Edit 12, v2.1, 2026-12-16: do not censor bullshit or shitty either. Shit, bullshit, and shitty are not censored. The Dolphin is only for real curse words.
- Edit 13, v2.2, 2026-12-16: meme rules. No same memes across three episodes in a row. Episode one memes cannot be used in episode two. Episode two memes cannot be used in episode three. No random memes. No out-of-context memes. No robotic timed meme placements. Memes must match the speech and the topic theme like sounds do. Pokemon talk gets Pokemon memes. Cat talk gets cat memes. Anime talk gets anime memes. The word said is the theme: if he says anime, play an anime meme at that exact word, never a generic reaction meme. Reuse inside one video is allowed, you can repeat the memes you use in the same video. If no proper meme in the 100-plus library makes sense, go get a new meme outside the 100. The library is now 100 plus. All memes get saved in Drive for future use. The library will have over 1000 memes one day because memes are gotten in the context of the episode and saved. Meme timing is exact: the meme plays when the trigger word is said, not before and not after. Example: if Git-FED says this girl is so strange, the strange meme plays when the word strange is said.
- Edit 14, v2.3, 2026-12-16: no sound louder than Git-FED's voice. This is a rule in the flow, not a preference.
- Edit 15, v2.4, 2026-12-17: fact checker is never automated and never a placeholder. Numbers are based only on listed facts that are right or wrong. The TTS must say all the false facts, or Muse is the one lying. Grade stamp added to the original end format only.
- Edit 22, v3.1, 2026-12-17: no score number unless all the issues are named. If no issues are found, the score is 100 percent. Each named issue loses 10 percent. The score is based on Muse actually looking for issues, so the score cannot be automated. Never lie about grades. If Muse does not look for issues and passes Git-FED every time, Muse is lying. Repeated identical scores across a wide range of topics make no sense. Some videos can be mostly wrong or 100 percent wrong, and the grade must say so when the listed issues prove it.

## How work is run

### Plan, progress, and proof

State the plan before acting when approval cards or visible side effects are involved, then wait for Git-FED's go. Do not just randomly start doing things. Once Git-FED orders the work, finish it, prove it, and redo it if he objects. Do not stall on approvals he already gave.

Progress reports come from the main agent. A progress report says only what is being done, the ETA, and the next task, unless Git-FED asks for a detailed report. Reports cannot be the same report repeated. Each report must carry fresh observed state: a file size that grew, a log line that changed, a stage that finished, a check that passed or failed. The ETA is labeled an estimate. Never sit silent and stuck for more than ten minutes. Report failures as they happen, not at the end.

Done needs proof Git-FED can check himself: episode number, episode title, duration, file size, sound numbers, Drive link, and the folder link. A worker's word is not proof. The main agent verifies personally before reporting done: fresh listing, exact size match in Drive, scanner numbers, and frames when the change is visual. Anything not personally re-checked is labeled not verified, never passed through as fact.

Show Git-FED videos one by one. Never dump episode files in chat. Finished episodes go in Drive and are reported with Drive links. One episode goes in chat only when Git-FED explicitly orders that episode in chat. Examples and test videos go in chat, never Drive, except when Git-FED orders a specific test saved in Drive. Only finished products go in Drive. The meme library in Drive is an ordered exception because memes are saved there for quick editing use and future episodes.

Save a copy of every edit so a VM restart does not lose work, but finished episodes live in Drive only after upload verification. Local copies of finished episodes are removed when Git-FED orders storage cleared. Half-built cache is not saved as work because half-built cache cannot be reused and uploading it slows encoding. Cache is saved in Google Drive after builds.

### Workers

Workers must follow the current workflow version. Every new workflow version replaces Muse3, all workers, and prebuilt stuff to match the new workflow, with this limit: only replace workers if needed. Old workers are okay if the videos being built right now do not need new workers. All workers are replaced and updated to the workflow version at the end of all workdays automatically.

Check each worker's workflow version before building. A worker on an old version does not build current videos. If Git-FED says stop delegating, stop at once and the main agent does the work. Only the main agent restarts a dead lane, because worker-launched restarts die when the worker run ends.

Parallel builds are allowed and wanted. Three total is enough for episode work: Muse3 plus two workers. Ten workers would overload the VM. Parallel builds never share one cache directory, one config, or one output file. Each episode has its own work directory, its own config, its own log, and its own listen scan.

### Cache

Every workflow change updates the cache fingerprint and clears prebuilt caches before building. No old prebuilt episode, old main render, old main-chat render, old hook, old card, or old final encode is reused after a workflow change. The December 15 episode four failure happened because the builder was fixed but an old cached main-chat render with the stretching avatar was reused. The fingerprint must include every visual and audio rule that changed: avatar animation, meme size, meme borders, meme selection rules, grade stamp, fact list, commercial choice, and sound volumes.

Keep cache in Google Drive. Cache is saved after builds, not during encoding. A cache zip in Drive is named for its batch date. Restoring cache from Drive never restores a stale fingerprint: if the fingerprint does not match the current workflow version, the cache is dead and the episode rebuilds fresh.

### Repos

The workflow, sounds, and memes are synced to the MuseAiBot MuseAi-YouTube-Editor repo by API only. Zero writes on Git-FED's GitHub account except an explicit one-action override in the moment. Never open github.com or github.io in the browser; API and curl only. Never disconnect or re-auth GitHub. A repo push is verified live with an exact-match check before it is reported. The daily repo update runs until Git-FED orders it stopped. Workflow v3.1 edit 22 belongs in the next repo update, with this markdown file as the source.

Podcast source recordings belong in Google Drive, never GitHub.

## The video itself

### One topic per video

First rule: one topic per video. Every video is one topic only. Never blend two random topics into one video. Never chop two topics into one episode. A video under ten minutes with more than one topic makes no sense, and a thumbnail is impossible for a video about two random topics. A podcast can be more than one topic. A short video cannot. If a source segment covers two topics, split it into two videos, one topic each. Episodes are five to ten minutes, one topic each, cut at natural breaks. A single video about one thing is not a podcast: do not chop it and do not call it a podcast. The full podcast contains every episode topic in order.

Git-FED records in one take. Never suggest he record, stop, or split a recording. Speed of speech is irrelevant. Long-form retention is the metric. Shorts retention is not the metric.

### Hook

The opening hook is black and white, about thirteen seconds, a clip of Git-FED saying the entire point of the episode. Slow zoom from 1.0x to about 1.35x across the full hook. The zoom ends exactly when the hook ends and never stops early. Upscale before zoompan to kill jiggle. Aim the zoom at a face or icon when there is one.

Bottom pop-up subtitles are on the hook, same style as the main video. No live chat on the hook or the intro. Chat starts with the main video.

Hook must land on speech, not silence. Hook times must land on actual speech, never inside a source silence where Git-FED is reading. The builder refuses a mostly silent hook, a hook with no transcript words, or a hook starting more than 1.5 seconds before first speech, and fails the build instead of shipping it. December 12 episodes five, seven, and eight shipped silent hooks because hook times landed inside long source silences. Verify hook audio level before the render finishes. Silent hook equals fail. Pick a speech hook and rebuild.

Hook and intro fade to black over the last second. Intro audio fades out clean before main speech starts. No intro music tail under his first words. The watch report checks the intro-to-main audio handoff every time.

Step 0 sound is checked. The hook is a preview; the moment stays in the main content in full.

### Silence

Remove silence. Never create silence. Creating silence negates removing silence and means the workflow was not followed. Silence spans inside the episode range are cut with small padding so words are not clipped. Sneezes, sniffles, and nose noises come out. Coughs and throat clearing stay unless Git-FED orders otherwise.

Nothing ends abruptly anywhere in the video. Every ending fades out properly, audio and video, no hard cuts to silence, no sudden stops. The main video audio fades lower over the last five seconds. The advertisement fades in and out. The TTS fades over its last second. Cards and memes are the hard in and out exception: no fade, by rule.

### Bad words and the Dolphin

Bad words are cut and replaced with the SpongeBob Dolphin censor sound. The subtitle keeps the word. The Dolphin plays a little lower than Git-FED's voice, never louder than his voice. Builder volume for the Dolphin is 0.82, about -26.4 LUFS, below his voice at about -25.84 LUFS integrated.

Shit is not censored. Bullshit is not censored. Shitty is not censored. Those three words stay in the video exactly as spoken, with no Dolphin over them. The Dolphin is only for real curse words. Existing videos are not rebuilt for this rule unless Git-FED orders a redo.

Moderator talk is cut only when Git-FED asks saying Muse3. Cut only on his Muse3 cue. No Muse3 cue means moderator talk stays in. A config with moderator cuts but no explicit Muse3 cue flag is ignored and the talk is kept, with a warning printed, never silently cut.

### Sounds

Only sounds Git-FED gave. No sound louder than Git-FED's voice. Every sound effect is the same volume as his voice or lower, never higher, never overtake his voice at all. No sound significantly higher than the other sounds. That is sound effect optimization: every sound measured against the other sounds and against his voice, numbers side by side in the report, sound LUFS or dB against voice LUFS or dB. Any sound above his voice fails, gets lowered, and gets measured again. No sound ships unmeasured. Dun Dun Dun is checked specifically every time it fires because it was still too loud on December 13.

Word-scan all sounds. Scan the transcript for every sound trigger word, then judgment checks the moment fits. Sounds are spaced at least twenty seconds apart, never stacked, zero overlaps ever, except Dolphin pairs on back-to-back bad words. Every report lists sounds used and sounds not used. Never omit the sounds section.

The sounds and their triggers:

- Dolphin: real curse words only. Shit, bullshit, and shitty never get the Dolphin.
- Bonk: only when making fun of himself or someone, mocking. At most one bonk per minute of video. A five minute video gets up to five bonks. A ten minute video gets up to ten.
- Man What: criminal activity. Murder, killed, kill, arrested, and close variants.
- GTA Wasted: death, someone got shot, someone passed away. Never for minors, ever. The scan enforces the minors guard.
- Dislike sound: when he talks about someone he dislikes, as often as it fits, no tight cap. Volume twenty-five percent below loudness-matched level, about -26.5 LUFS instead of -24.
- Cinematic Boom: on this is not good at all and close moments. About three per video maximum.
- We'll Be Right Back: on a break or pause moment that fits.
- Dial Up Internet: on thinking hard.
- Why You Always Lying: on a liar moment.
- FF Victory Fanfare: on the end card, fading with the card.
- Nope: on a plain no moment.
- Rizz: on an attractive or smooth moment.
- Cartoon Running: on running or escaping.
- Metal Gear Alert: on something concerning.
- Dun Dun Dun: on a big troublesome reveal. Volume halved from loudness-matched because the sting sits on top of speech otherwise.
- Subscribe chime: full length 1.72 seconds, never shortened.
- Fast Whoosh: intro and outro, volume 0.4. The outro whoosh and last five second fade belong at the end of the main content. No whoosh over the ad, but the ad must fade out at its end.

Library-only sounds stay in the library and are not in this flow unless Git-FED orders them in: Got EEM, Goat Scream, FAHHH, Disgusting, You What, Weirdo.

Banned sounds, never use: thud, Vine Boom, record scratch, bruh, Pokemon sounds, YouTube Popular Pack, and the old Man What recreation. The new Man What Git-FED gave on December 4, slowed to 0.65x, is approved and is not the banned one. Silent memes are allowed. Meme audio is never allowed.

### Subscribe GIF

His subscribe GIF plays at the start: subsribe-youtube.gif, the one he provided, scale 600:-2. Never subscribe-animated.gif. That one is banned.

### Subtitles

Bottom pop-up subtitles, bottom center, DejaVu Sans Bold 64, word by word. Current word bright yellow. Earlier words white. Black outline 4, soft shadow 2, no black box. Phrases up to four words. Pop scale eighty percent to one hundred ten percent in one hundred twenty milliseconds, settle at one hundred percent by three hundred milliseconds. MarginV 70. Subtitles stay clear of the chat, the avatar, the cards, and the memes. The last subtitle clamps to the end of speech so it does not hang into the summary card.

Subtitle timing comes from the transcript word timings. If the transcript is wrong, the subtitles are wrong, so transcript words are normalized and checked before building.

### Live chat

Transparent live chat beside the video. Header at y=164. Window y=250 to 718. Newest message at the bottom. Messages pop in at the bottom and scroll up. Pop-in jumps, never slides from the bottom, never near the subtitles. Panel full from the first frame, never reset. Pace about one message every 1.5 to 2.5 seconds. Panel about twenty percent of the frame, video about eighty percent. No dark backing. No chat on the hook or intro. Chat header stays low enough that the top is never clipped. Summary chat clip behavior stays unless Git-FED orders a change.

Chat messages are generated, and that is known and accepted for chat only. Generated chat is never presented as real viewers. The fact checker and the memes do not get the chat treatment: facts are checked for real and memes are chosen for context for real.

### Avatar

Super Muse 3 avatar, bigger, bottom-right, no background. Source image: ~/workspace/user/media_library/image/340d3eef-0e92-4236-9b9e-f277e22b0ce4.png, 1254x1254 RGBA transparent. Processed main copy 298x300. Main avatar 300 pixels tall, overlay y=855 on 1920x1080 so seventy-five pixels, twenty-five percent, sits below the bottom edge of the screen. Clear of the subtitles and clear of live chat text. Dark edge, no white fringe. Never the old avatar again.

Animation is avatar-test-6, approved YES by Git-FED on December 15, 2026, fake flip no stretch. Very slow nonstop slight horizontal fake flip, like about to turn left or right but never completing the turn. Clearly 2D. Perspective narrowing: the far edge gets shorter, the near edge keeps original height, the center drifts toward the turn. No stretching. No squashing. No sliding. No vertical sway. No tilt. No stops. Never exceeds original bounds. Nothing grows past the original size. Regular cycle four seconds. Speeds up slightly, 2.8 second cycle, only when a sound effect plays, not when a meme plays, then returns to regular speed. Two speeds only. No fast movement. A still staring avatar is scary, so the avatar never sits still.

The old builder bug squashed avatar width from eighty-six to one hundred percent with the right edge pinned, which read as stretching. That is banned. The fix is a perspective fake horizontal flip on a fixed canvas. The cache fingerprint includes the avatar animation so an old stretching render can never be reused.

The same Super Muse 3 avatar appears on the TTS opinion card, bottom-left, 272 pixels tall, x=10 y=768, fading in as speech starts and fading out as it ends, clear of the chat bubble. Avatar and bubble are gone after the speech.

### Pop-up cards

Pop-up cards are generated fresh for the episode and deleted after use. No sound. No fade. Hard in and out. Original test style: bold filled icon, thick border, huge text, key word colored to match the icon, each card its own color, static. No animation. Animation ruined the cards with thin gold outlines, all the same color, smaller and wider. Cards sit at 480x360, x=40 y=430.

Card rate is unchanged unless Git-FED orders a change. He never ordered fewer cards and never ordered a usual rate change. The old spec was about one card every thirty seconds, four cards per two minutes. Episode one of December 15 had three cards and Git-FED noticed fewer; the answer is the rate was never ordered changed, so the rate does not change on assumption.

Cards never compete with memes. A card overlapping a meme window is dropped or retimed so nothing competes with the meme. Nothing overlaps anything: not cards over memes, not memes over chat, not cards over subtitles.

Clarification images, a person's face when Git-FED praises them, the game picture when he talks games, and a meme joke only when the joke is already there are visuals on demand. More images than memes when images are ordered, because memes are finite and too many makes him look like a joke, a non-serious YouTuber. Serious and simple beats busy. Copyright stays careful: stills are lower risk than clips, clips are capped and used for retention, and fetched material only comes from the library or ordered sources.

### Memes

Memes are context specific. Memes are never automated. Memes are never random. Memes are never out of context. Memes never pop up robotically or on a timer. If the placement timing is automatic feeling, the meme selection is wrong even when the meme itself is funny.

Understand the meme before using it: what it looks like, what it means, and where it belongs. The meme must add up to the speech. Cop talk gets a cop meme. Pokemon talk gets Pokemon memes. Cat talk gets cat memes. Anime talk gets anime memes. The word said is the theme: if he says anime, play an anime meme at that exact word, never a generic reaction meme. Subjective topic themes every time: the meme theme matches the topic being discussed, not just a generic reaction. Even a timed placement must be themed on the topic.

Meme timing is exact. The meme plays when the trigger word is said, not before and not after. Example: Git-FED says this girl is so strange, and the strange meme starts on the word strange. Trigger only on exact match words: the meme meaning must exactly match the words Git-FED is saying at that exact second, and the meme lands on that word, never a loose or generic fit. The transcript word timing is the trigger timing. Whole second rounding that moves the meme off the word is wrong when it makes the meme land before or after the word.

Meme spacing still applies inside context selection: memes cannot play over each other, one meme at a time only, never overlapping, never back to back. At least 7.5 seconds clear after the last meme ends. A meme must play by thirty seconds after the last meme ends, and the first meme by thirty seconds after the main starts, when a context-correct meme exists in that window. Context beats the clock: never force a wrong meme in just to hit thirty seconds. If no proper meme makes sense in the window, go get a proper meme or leave the gap and say so in the report.

Reuse inside one video is allowed. You can repeat the memes you use in the same video, like sounds repeat. There is no rule against reusing a meme inside one video. The builder picking each meme only once was a builder habit, not a rule.

No same memes across three episodes in a row. Episode one memes cannot be used in episode two. Episode two memes cannot be used in episode three. The ban carries across the batch in episode order, and the meme list for each episode is reported so the no-overlap claim can be checked: episode number, meme name, trigger word, and start time for every meme.

The library is 100 plus memes and growing toward 1000 plus. If no proper meme in the library makes sense for the moment, go get a new meme outside the 100. Get memes in the context of the episode. Save every new meme in Drive for future use, numbered past 100 in order, silent, in the meme library folders. December 16 evening added memes 101 to 115: ai-glitch, ai-robot, back-in-my-day, boxing-ring, boxing-staredown, chef-kiss, computer-struggle, greek-gods, horoscope-stars, mewtwo-battle, olympus-game, two-factor, will-smith-spaghetti, zeus-lightning, and zodiac-wheel.

Meme library in Drive: clips folder https://drive.google.com/drive/folders/1sCi4PYN6HsJslNFrMHLGAXrLIUrC4Hhs with silent 1920x1080 clips, images folder https://drive.google.com/drive/folders/1SkMfyXmN7GQ8hc-CpIywPmXE1jl0KV8k, and the old mixed folder https://drive.google.com/drive/folders/1w5ITNe-A67KTv-UUImXOhsVSJhDyl4By whose move or delete needs Git-FED's go and a plan. Git-FED's phrase is use those 100 memes if drive, now read as use the 100-plus library in Drive.

Meme size and placement: center, bigger, 720x540 at x=600 y=230 on 1920x1080, bottom edge y=770, clear of the subtitles at about y=940 to 1010, never touching or covering the subtitle line. Meme size has not changed since episode one and does not change on assumption. Equal meme images and meme clips, example five images and five clips, both the same pop-up size, neither counted as the other. Still pictures in MP4 wrappers are meme images, not playable clips.

No borders. Crop-fill, never pad. Trim baked-in border bars first, then crop-fill to 720x540. Padding with black bars is a border and fails. Double and triple check every meme frame at start, middle, and end. A meme whose border cannot be fixed gets removed and replaced, never shipped with borders.

Memes are silent. No meme audio is ever mapped. No fade in or out. Hard in and out. Git-FED's voice keeps going underneath. Length of a meme clip does not matter when the context and timing are right, but a meme never covers the next trigger moment or drags over a card, the chat, the avatar, or the subtitles.

Zero-byte meme files in the library get replaced before building, never shipped as black frames.

### Commercials

Two commercials alternating, one per video. Odd episodes commercial one, the Git site commercial. Even episodes commercial two, the It Speaks commercial. Episode one, three, five, seven, nine get commercial one. Episode two, four, six, eight get commercial two. The full podcast keeps the same alternation episode by episode, verified by frames from each episode commercial. A wrong commercial in an episode means that episode re-encodes with cleared caches and passes the listen check again before it counts as done.

The commercial plays after the TTS opinion and the brought-to-you-by line. Ad fade in and out both stay. Audio fades out and video fades to black over the final seconds of the ad. No whoosh over the ad. Nothing abruptly ends.

Git-FED asked whether to keep adding commercials or whether more would be overkill. The answer given was two is enough. No order to add more commercials exists. Do not add a third commercial on assumption.

### TTS opinion, fact check, and grade

The spoken TTS is Muse's opinion on the video, not a summary read aloud. The on-screen card can summarize. The spoken words are Muse's own thoughts. Entertain or cut the opinion in half. Card duration follows the TTS audio length plus buffer. Speech is never trimmed or squeezed to fit a fixed card. No zoom on the summary card; hook zoom stays on the hook. Black and gold chat bubble beside the avatar, opinion words phrase by phrase, fading with the avatar. TTS is loud stereo and measured like every other sound: no sound louder than Git-FED's voice applies to the summary, the ad, and the end card too.

Fact checker is never automated. Fact checker is never a placeholder. The old true and false numbers were automated placeholders with no listed facts behind them, repeated scores like seven true and three false across unrelated topics, and that made the videos lies. That is banned forever. The builder refuses to build without listed true facts and listed false facts. A config with only numbers and no fact lists fails the build.

Muse actually fact checks the episode. Muse looks for issues on purpose. The score is based on Muse's fact checking, so the score cannot be automated. If Muse does not look for issues, Git-FED passes every time, and that is lying. Never lie about grades.

Scoring: start at 100 percent. No issues found and named means 100 percent. Each named issue loses 10 percent. No score number is given unless all the issues are named. The TTS says all the false facts out loud, every one, or Muse is the one lying. The yellow bottom text and the TTS are the only places the grade changes the original end format.

Topic focus: the score is based on what the video is about and which claims about that topic were false, and nothing else really matters. Example: a video about dogs where Git-FED says all dogs are dangerous but all cats are nice, the claims focus on the dog claim, not the cat claim. Off-topic claims do not drive the grade. Factual statements, including factual off-topic statements, are listed as true facts and support a higher grade. False statements lower the grade. The grade never goes above 100 percent, and true facts never cancel a named false issue: each named issue still loses its 10 percent. General claim counting across everything said goes all over the place and is banned. There is no ten-claims-per-video rule. Git-FED does not only make ten claims per video, and saying so makes no sense.

Grades and colors: 100 to 90 percent is A+, green. 90 to 80 percent is B, blue. 80 to 70 percent is C, orange. 70 to 60 percent is D, purple. 60 to 50 percent is F, red, which means the video failed to be truthful. Anything below F is ungradable. Builder boundaries: 90 and above A+, 80 and above B, 70 and above C, 60 and above D, 50 and above F, below 50 ungradable. Each letter has its own color and the color never changes: A green, B blue, C orange, D purple, F red.

The world does not need to know the grading system. They just need a stamp. No grading explanation in the video. The stamp is the only new visual element, taken from the stamp design and brought over to the original end format. The wrong sample version is never shown again. If the end does not look like the original format, it is 100 percent wrong.

Original end format rules: take the tail end of a video already made as the reference. Only change the yellow text at the bottom and the TTS. Do not change the summary. Do not change the layout. Do not remove anything else. Remember this format and never change it, only edit it. The grade pops inside the TTS speech, right as the true and false statement portion is spoken. The stamp does not drag into the next scene: it fades out before the commercial and never sits over the commercial or the end card unless Git-FED orders it there. The score shown is a percentage with the letter grade.

Worked example, December 16 evening episode one, I Can't Get Through Blood of Zeus: seven listed true facts and three listed false facts. False facts spoken in the TTS: Greek mythological gods are zodiac signs. All mythologies have their own zodiac signs. Greek mythology figures are all related to one guy. One hundred minus three issues at ten percent each equals seventy percent, Grade C, orange stamp.

Fact-check care rules: never mark a claim false when it is unverifiable. Unverifiable claims get silence, not a deduction. Crime claims get extra care. Obvious claims do not need checking theater. Confirmed false claims need a real basis Muse can state. Opinions are not facts and are not graded as facts. True and false counts are never invented. If Muse cannot name the issue, Muse cannot deduct for it.

### End card and outro

After the ad, Git-FED's own end card video plays, never a black screen, never a generated replacement. Mascot, thanks for watching, like and subscribe, fedpromptly. Scale 1920x1080, thirty frames per second, fade in half a second, fade out last second. FF Victory Fanfare over it, loudnorm -24 LUFS, fade in half a second, fade out from eight seconds over the last two seconds, music ends with the ten second video. Subscribe chime plays full length over the outro. He leaves room for his own YouTube end screen elements. No repo promo on the end card.

All tests include outros. Every test video follows the full workflow, no shortcuts, memes center, outro and end card included, listen proof numbers included. No test without an outro.

### Listen check, watch check, and proof

Sound check law: listen, do not just look. The sound scanner at ~/workspace/video-editor/sound-scan.py listens to the whole finished video and reports every silent stretch plus sound levels at hook, intro, main, middle, end, summary, ad, and end card. Any silent stretch over two seconds anywhere is a fail. A silent beginning is a fail. Exactly two seconds is reported and watched, over two seconds fails. No upload until pass.

Listen again after any fix, with new numbers. No fix is done until the scanner passes again. Eyes plus sound: frames viewed and sound measured. Looking at frames alone is not watching. Watching frames is what shipped silent-hook episodes in December.

Muse watches every finished video before delivery and reports issues with timestamps: overlap, clipping, cut words, audio problems, fades, pop-up card, avatar, chat, subtitle placement, meme context, meme timing on the trigger word, commercial correctness, grade stamp placement, and the intro-to-main audio handoff. The report ends with a verdict, acceptable or not acceptable, and what was fixed or still needs fixing. No video is delivered unwatched. No report is skipped.

Proof in every report: episode number, title, duration, size, sound scan numbers at hook, intro, main, middle, end, summary, ad, and end card, silent stretches, pass or fail, meme list with trigger words, fact list with true facts and false facts and the grade math, sounds used and not used, Drive file link, and Drive folder link as plain URLs. No proof shown means not done. Git-FED should never have to ask for proof or links.

Upload to Drive the moment a video is built, watched, and verified, one at a time, never all at once, and verify the Drive size matches the local size exactly. Files over about one gigabyte time out on Drive, so a big full podcast splits into Part 1 and Part 2 at a topic break, each with fade and end card. Never hold a finished video back waiting for approval when the batch order already covers it. Test episode one gates the batch when Git-FED orders a test first: make episode one, or whatever episode is fastest for a test, then wait for his verdict before finishing the rest. When he orders episode two started but not finished in case episode one is wrong, episode two starts and stops unfinished, and the whole podcast preparation continues.

### Folders, titles, and playlists

Shorts, episodes, and podcasts are different and go in different folders. Episodes go in a new 100% edited YYYY-MM-DD folder inside Videos for every batch, one topic per video. Full podcasts go in 100% edited podcasts, never in an episode folder. Shorts go in shorts 100%, never in an episode or podcast folder. Drive main folders are Videos, Repo Backups, Games and Art, Muse Team, GitHub, and Screenshots. Nothing loose in Drive root. Consolidate into the mains. Daily Drive organizing scans, moves, and renames, and delete candidates wait for Git-FED's approval. Nothing is deleted on a scan's say-so.

Good YouTube titles with every batch: one title per video in a TITLES file uploaded into the same Drive folder as the videos. File names stay as they are. The TITLES file is what Git-FED copies from when uploading. When Git-FED says you have new videos to title, that means everything, videos and Shorts, following the titling workflow file.

Playlists: podcasts go to Late Night with Git-Fed, episodes go to MuseAi by Meta. Never create a missing playlist. Stop and report instead. Description links are fedpromptly.com/social, fedpromptly.com, gitlab.com/fedpromptly, and muse.ai/join with code 5F2V31 where the format uses it. Workers.dev and pages.dev URLs never go in anything public.

### Shorts

Workflow 2 for Shorts: portrait 1080x1920, under three minutes. Shorts come from the raw podcast, never from finished episodes. Read the whole podcast, cut bad words except shit, bullshit, and shitty, one topic per short, summary plus TTS plus ad, TITLES file in the shorts folder. Silent summary cards fail the sound check and get fixed with spoken summaries stretched to cover the card. Cross-posting Shorts is a separate ordered lane with duplicate checks, never assumed from building them.

## Builder details that must not regress

- Hook builder refuses a mostly silent hook, a hook with no transcript words, or a hook starting more than 1.5 seconds before first speech.
- Moderator cuts without an explicit Muse3 cue flag are ignored and the talk is kept.
- Fact builder refuses to build without listed true_facts and false_facts. Numbers alone never build.
- Grade math in the builder: trustworthy percent equals max(0, 10 minus false issue count) times 10, which is 100 percent minus 10 percent per named issue. Grade boundaries and colors match this file.
- Meme popups are center 720x540 at x=600 y=230, silent, no fade, hard in and out. Legacy full-screen meme splice behavior is removed and stays removed.
- Popup cards overlapping a meme window are dropped. Cards stay 480x360 at x=40 y=430.
- Avatar main 300 pixels tall at y=855. TTS avatar 272 pixels tall at x=10 y=768. Perspective fake flip on a fixed canvas, never width squash with a pinned edge.
- Dolphin volume 0.82. Bonk volume 0.53. Subscribe chime volume 0.35. Fast Whoosh volume 0.4. Man What volume 0.31. GTA Wasted volume 0.97. Dislike factor 0.75 below loudness-matched. Dun Dun Dun factor 0.5 below loudness-matched. Every volume still measured against the voice in the finished video, because file loudness and finished loudness are not the same claim.
- Subtitle style: DejaVu Sans Bold 64, white with yellow current word, outline 4, shadow 2, MarginV 70, phrases up to four words, pop eighty to one hundred ten percent in one hundred twenty milliseconds, settle by three hundred milliseconds.
- Cache fingerprints include workflow version, avatar animation, meme rules, fact list, grade, commercial, and sound volumes. A fingerprint match is the only reuse permission.
- Sound scan runs on the final file after final encode, writes listen-scan.json, and refuses build OK on fail.
- Edge TTS and downloads go through the local forwarder when direct routes fail. Drive uploads verify exact size after upload. A timed-out upload is not a saved upload until a fresh listing proves the file and size.
- Never fake verify. No listing, no probe, no receipt, no live size, no frames, and no silence numbers means not verified. A worker's word is not a pass without main-agent verification.

## What is still open

- Workflow v3.1 edit 22 repo push is not yet verified. It goes in the next daily repo update or sooner if Git-FED asks, API only to MuseAiBot, live exact-match verified, commit and link reported.
- December 16 evening episodes two through seven need the v3.1 fact check and meme rules before they count as finished. Episode two was started and stopped unfinished. Episode three in Drive is still the old v2.1 build, not a redo. Three podcasts may need redoing for placeholder fact scores, on Git-FED's call after episode one verdict.
- Avatar test six Drive save was ordered December 15 and timed out twice. It is not confirmed saved. Retry only if the order still stands, verify exact size in Videos, report the link.
- Drive delete candidates wait for approval: extra episode copies and duplicate build reports. Delete only after approval, then verify.
- Old mixed meme folder cleanup needs Git-FED's go and a plan.
- Long sound trim question stays open. TTS sound demo in chat is still owed when Git-FED picks candidates. Candidate sounds are picks only until he chooses.
- Shorts next number and cross-post queue live in their own lane and get verified fresh before any claim.


Universal meme rule: whatever topic word he says, play a meme of that exact topic at that exact word. Dogs get dog memes, cars get car memes, money gets money memes, games get game memes, every topic gets its own meme, never generic.

Meme detail: read transcript word by word, find topic nouns, match meme image or clip to that noun, verify frame shows topic, reject generic reaction if topic meme exists or can be fetched, save new topic meme in Drive, list every meme with timestamp, trigger word, topic, and what he was talking about.
Examples: Zeus gets Zeus, Olympus gets Olympus, zodiac gets zodiac, anime gets anime, Pokemon gets Pokemon, cat gets cat, dog gets dog, money gets money, car gets car, cop gets cop, game gets game. If no topic meme in library, fetch one, save Drive, number it, reuse inside video allowed, banned next episode.

Each meme must match the topic it is appearing in or else no meme should play. Stop using placeholders if you cannot get it right.

A worker must watch and confirm what in the workflow was not met or added. If there is no worker report, the flow was not followed.

Test episode one goes in chat, not only Drive link.

Tests and episode one only go to Drive upon approval. No worker report means not watched, done incorrectly, immediate redo.

Worker report results must say what part of the flow was not followed and why.

Gaming topics get game memes.

Update label v3.1 edit 22: Rule #1, context memes, gaming memes, worker report number and why, tests in chat, paragraphs, topic dash meme example.
Added 2026-12-17 01:24 EST: show date and time when something was added.
Added 2026-12-17 01:25 EST: version v3.1 edit 22.
Added 2026-12-17 01:25 EST: automatically update version, edit, date, time every addition.

Added 2026-12-17 01:25 EST: title says update the version.
Added 2026-12-17 01:26 EST: every small change gets a new version no matter what.


Added 2026-12-17 01:26 EST: v5.0 edit 41. Teach old and new workers the meme example from transcripts-list.md. Format is topic - universal meme choice, for example student loans - money meme, college - school meme, gaming - game meme, Blood of Zeus - mythology meme, zodiac - zodiac meme. Where memes go: read the transcript word by word, find the exact topic word Git-FED says, and play a meme of that exact topic at that exact word, not before it and not after it. If no meme matches the topic being talked about at that moment, no meme plays. Never fill a gap with a generic reaction placeholder.
Added 2026-12-17 01:30 EST: memes can be duplicated just not one after the other, same meme cannot play in a row, save all memes in Drive for later use, reuse memes any video but not same memes 3 videos in a row unless part 1, 2, 3 series like Endeavor.
Added 2026-12-17 01:37 EST: skip every other meme for now, bring back pop up cards, better for tokens.
Added 2026-12-17 02:09 EST: cannot forget anything on flow or do anything not on flow.
Added 2026-12-17 02:09 EST: anything in video not on flow must go.

Added 2026-12-17 02:17 EST: top of flow only add workflow, miss nothing.
Added 2026-12-17 02:31 EST: TTS needs to match letter grade.
Added 2026-12-17 02:32 EST: create intro first with no subtitles.
Added 2026-12-17 02:38 EST: no subtitles in ep intro.

Added 2026-12-17 02:38 EST: no subtitles ep intro bigger at top.

Added 2026-12-17 02:40 EST: never add outside flow, top.
Added 2026-12-17 02:41 EST: ep intro is black and white.
Added 2026-12-17 02:42 EST: workers check intros for subtitles when done.
Added 2026-12-17 02:43 EST: grade stamp not early, not past grading screen.
Added 2026-12-17 02:46 EST: automatically clear cache, fingerprint workflow version, three pieces intro main ending check join.

Edit 38, v5.0, 2026-12-17 12:00 EST: YOU HAVE TO GO GET MISSING OR LOOSE MATCHES OFF THE INTERNET AND ADD THEM TO THE VIDEO.

Edit 39, v5.0, 2026-12-17 12:03 EST: all videos must have a minimum of 10 memes. Workers must go get missing or loose memes off the internet and add them.

Edit 40, v5.0, 2026-12-17 12:05 EST: progress report must include meme count per video. Collect skipped memes first save reuse then rebuild.

Edit 41, v5.0, 2026-12-17 14:13 EST: minimum 10 memes per video replaces 5.
