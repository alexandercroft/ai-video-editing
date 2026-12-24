# AGENTS.md — editing a talking-head video

Instructions for an AI coding agent (Claude Code, Codex and others). Reply in the user's language. Background and reasons: [README.md](README.md), Russian: [README.ru.md](README.ru.md).

## Hard rules

1. Never modify, rename or delete source files. Write only to the work and output folders.
2. Do not cut until the user has approved the cut plan.
3. Never ask for passwords or keys in chat. If an installer needs a password, give the user the command to run.
4. Report what you checked, what you did not check and what failed. You cannot hear the audio: say so and ask the user to listen.

## Order of work

1. **Tools.** Check `ffmpeg`, `ffprobe`, `python3`, and `mlx_whisper` or `faster-whisper`. For graphics, also check `node` and `hyperframes`. If something is missing, follow [prompts/install.en.md](prompts/install.en.md).
2. **Inventory.** Run `ffprobe` on every take: duration, size, frame rate, codec, audio.
3. **Transcript.** Extract 16 kHz mono WAV. Transcribe each file separately with word timestamps and the correct language.
4. **Repeats.** Whisper may merge or drop identical phrases. Find speech segments with `silencedetect` and compare them with the text. Transcribe any segment without text on its own.
5. **Cut plan.** Show two tables: kept (phrase, take, in, out, reason) and removed (what, where, reason). Wait for approval.
6. **Cut.** Take the cut points from the audio, not from raw Whisper timestamps. Write `edl.json` and run `python3 scripts/cut.py SOURCE edl.json OUTPUT`. The script handles one source file; with several takes, cut each one and join the results.
7. **Graphics, if asked for.** Show still frames before rendering the whole video. Keep the face clear. Check that the font covers the language.
8. **Loudness.** Aim for −14 LUFS and at most −1 dBTP. Measure the result with `ebur128`.
9. **Check the finished file.** Compare the duration with the plan, look at a contact sheet and at frames around every join, transcribe again and compare with the approved phrases. If a phrase is missing, transcribe that segment separately before calling it an error.

## Other tasks

- Motion graphics from scratch: [guides/motion.en.md](guides/motion.en.md). Do not render before the storyboard is approved.
- Captions: [guides/captions.en.md](guides/captions.en.md).
- Final check: [guides/review.en.md](guides/review.en.md).
- YouTube chapters: [guides/chapters.en.md](guides/chapters.en.md) and `scripts/chapters.py`.

## Changes

Change only what the user named. Save a new version instead of overwriting the previous one.
