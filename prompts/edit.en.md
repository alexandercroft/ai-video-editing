# Editing prompt

**English** · [Русский](edit.ru.md)

Put your takes into "Source", open the "Editing" folder in Claude Code or Codex, fill in the top block and paste the text.

```text
Edit a talking-head video from the "Source" folder.

Format: [9:16 / 16:9 / same as source]
Audience and topic: [one sentence]
Spoken language: [English]
Script: [file or "none"]
Graphics: [none / captions only / captions and accents]
Colors and font: [ ]
Music: [file or "none"]

Rules:
- Do not change the source files. Drafts go to "Work", the result goes to "Done".
- Keep the frame rate of the source.
- Do not invent words for me or change the meaning.

Steps:
1. List every take: duration, size, frame rate, audio.
2. Transcribe each one with word timecodes. Check whether Whisper dropped any repeats.
3. Pick the best attempt at each phrase. Show two tables: what stays and what you cut, with reasons. Wait for my "yes".
4. Cut slips, repeats and long pauses. Check cut points against the audio: Whisper is off by fractions of a second.
5. If graphics are needed, show 3–5 still frames first. Do not cover the face. Render the full video after my "yes".
6. Level the loudness: around −14 LUFS, peaks no higher than −1 dBTP. Music is always quieter than the voice.
7. Transcribe the finished file again and compare it with the plan. Look at the frames around every join.

At the end, tell me where the file is, what you checked, what you could not check and what I should listen to myself.
```
