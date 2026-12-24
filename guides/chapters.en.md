# YouTube chapters

**English** · [Русский](chapters.ru.md) · [Back to contents](../README.md)

How to get a list of timecoded chapters for a long video, stream or lesson. The AI agent writes the chapters, and a script checks that the times are real.

## Steps

1. Extract the audio and transcribe it. An hour of recording may take several minutes or more, depending on your computer.

```bash
ffmpeg -i talk.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le talk.wav
mlx_whisper talk.wav --model mlx-community/whisper-large-v3-mlx --language en \
  --condition-on-previous-text False --output-format tsv --output-name talk --output-dir .
```

`--condition-on-previous-text False` makes Whisper less likely to get stuck repeating one phrase.

2. Group the text by minute for the agent:

```bash
python3 scripts/chapters.py blocks talk.tsv > blocks.txt
```

3. Paste the prompt:

```text
Read all of blocks.txt. Write YouTube chapters and save them to chapters.txt.
Line format: "0:00 — Title", after an hour "1:02:30 — Title". The first chapter is 0:00.
A chapter starts where the topic changes, not every N minutes. 8–15 chapters per hour.
A title is up to 60 characters, in the viewer's words: what they will learn. Do not invent anything that is not in the text.
Take the exact start of each topic from talk.tsv.
Then run scripts/chapters.py check and fix the errors.
```

4. Check the list. The last number is the video length in seconds:

```bash
python3 scripts/chapters.py check chapters.txt talk.tsv 5400
```

Under each chapter the script prints the words spoken at that moment, so you can see whether the timecode leads to the right place.

5. Paste the list into the video description.

## What YouTube requires

The first chapter is 0:00, there are at least three, the times go in order, each chapter is at least 10 seconds long. The script checks all four. Source: [YouTube Help](https://support.google.com/youtube/answer/9884579).
