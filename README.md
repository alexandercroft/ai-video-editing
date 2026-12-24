# AI video editing: the basics

**English** · [Русский](README.ru.md)

How to edit a talking-head video with Claude Code or Codex: what to install, how to lay out the files, which prompts to paste and how to check the result. By **Alexander Croft (Александр Крофт)**.

This is the written companion to the video ["ChatGPT and Claude edit my Reels and YouTube videos"](https://youtu.be/XYCBvTXZZi4) (in Russian). It is written for people and for AI agents: give your agent the link to this repository and ask it to follow [AGENTS.md](AGENTS.md).

## In short

1. Install Claude Code or Codex.
2. Paste the [install prompt](prompts/install.en.md). It sets up FFmpeg, Whisper, yt-dlp and HyperFrames.
3. Put your takes into the `Source` folder.
4. Paste the [editing prompt](prompts/edit.en.md). The agent shows a cut plan and waits for your "yes".
5. Watch the video and send your changes as a list with timecodes.

## Guides in this repository

| Guide | What is inside |
|---|---|
| [Motion graphics: from brief to storyboard](guides/motion.en.md) | brief, style, storyboard, a critic prompt |
| [Caption rules](guides/captions.en.md) | how to split, how long to keep, where to put |
| [Video review checklist](guides/review.en.md) | what to check before publishing |
| [Template for changes](guides/changes.en.md) | how to ask so that the agent gets it right |
| [YouTube chapters](guides/chapters.en.md) | timecodes from a transcript, with a checking script |

## What to install

| Tool | What it does | Required |
|---|---|---|
| **Claude Code** or **Codex** | Understands the task and runs the other programs | yes |
| **FFmpeg** | Cuts, joins, converts, levels loudness, exports | yes |
| **Whisper** (large-v3) | Turns speech into text with timecodes. The agent uses that text to decide where to cut | yes |
| **Python 3** and **Node.js** | Whisper and HyperFrames run on them | yes |
| **HyperFrames** or **Remotion** | Captions, cards, infographics | for graphics |
| **yt-dlp** | Downloads reference videos | optional |

On an Apple Silicon Mac, install Whisper as `mlx-whisper`; on Windows and Intel Macs, as `faster-whisper`. The large-v3 model is about 3 GB and downloads on first use.

## Project folder

```text
Editing/
├── Source/        camera takes, never modified
├── References/    3–5 videos whose style you like
├── Assets/        logos, fonts, music, sounds
├── Work/          transcript, cut plan, drafts
└── Done/          finished videos
```

## The process

1. **Inventory.** Duration, size, frame rate and audio of every take.
2. **Transcript.** Whisper returns the text with a timecode for each word.
3. **Cut plan.** Two tables: what stays and what goes, with reasons. No cutting before you say "yes".
4. **Rough cut.** The best takes, without pauses and slips.
5. **Graphics.** Captions, accents, infographics. Still frames first, then the render.
6. **Sound.** Voice first, music quieter, loudness around −14 LUFS.
7. **Check.** The finished file is transcribed again and compared with the plan.

## Basic rules

### Cutting
- Never change the source files. Everything new goes into a separate folder.
- Start a piece right before the first word and end it right after the last one, before the speaker looks away.
- Pauses shorter than 0.30 s can stay. Shorten longer ones to about 0.10 s between words, 0.12 s after a comma and 0.16 s after a full stop. This is my own norm for fast-paced videos.
- Check every join: no clipped word, no jump in the middle of a gesture.
- Keep the frame rate of the source.

### Transcript
- **Whisper timecodes are not frame-accurate.** On one of my takes, word starts were 135 ms early on average, and up to 360 ms early after pauses. Check the cut point against the audio level.
- **Whisper drops repeats.** Two identical phrases in a row may come back as one. Look for repeated takes in separate speech segments, not only in the full text.
- Transcribe files one at a time, each with its own output name.

### Captions and graphics
- Keep captions short: 1–3 words at a time. Keep prepositions and conjunctions with the next word.
- Do not cover the face or mouth.
- Check that the font has the letters of your language.
- Use an effect where it helps the point: a list → side panel, a term → label, the key word → accent. Leave air between effects.
- Place a word behind the speaker at head level, not near the hands: the mask breaks on moving hands.

### Sound
- Aim for −14 LUFS with peaks no higher than −1 dBTP.
- Music and effects must not be louder than the voice, even in pauses.
- The agent does not hear the video the way you do. Listen to the music and the joins yourself.

## Commands

Tested on 24 December 2026 on macOS with FFmpeg 9.1 and mlx-whisper: a 25-second take, two pieces cut and joined, loudness, transcribed again.

```bash
# what is this file
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of compact take.mp4

# audio for the transcript
ffmpeg -i take.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le take.wav

# text with word timecodes (Apple Silicon); set your language
mlx_whisper take.wav --model mlx-community/whisper-large-v3-mlx --language en \
  --word-timestamps True --output-format json --output-name take --output-dir .

# where the pauses really are (tune the threshold to your room noise)
ffmpeg -hide_banner -i take.wav -af silencedetect=noise=-35dB:d=0.3 -f null -

# cut by a list: [{"in": 10.95, "out": 16.0}, {"in": 18.2, "out": 23.45}]
python3 scripts/cut.py take.mp4 edl.json rough.mp4

# loudness
ffmpeg -i rough.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null -

# contact sheet: this is how the agent looks at the video
ffmpeg -i final.mp4 -vf "fps=2,scale=240:-2,tile=6x4" -frames:v 1 -update 1 sheet.png
```

## How to ask for changes

Send a list with the time and the result you want:

```text
1. 0:35 — the word flies in too sharply, make it smoother.
2. 0:48 — use two columns instead of the list.
3. 0:50 — remove the pause before "that's why".
Leave everything else as it is.
```

## FAQ

**Can ChatGPT or Claude edit a video on its own?**
Yes, through Codex or Claude Code. The model does not cut video itself: it drives FFmpeg, Whisper and a graphics engine. Rough cuts work well; graphics depend heavily on your brief.

**Is a $20 subscription enough?**
In my experience as of September 2026, a one-minute reel made from seven minutes of footage with heavy graphics used up two or three five-hour sessions in ChatGPT Plus. A simple cut without graphics takes less. Limits change, so check the current terms.

**HyperFrames or Remotion?**
HyperFrames builds video from HTML, Remotion from React. One is enough to start. Remotion has its own license for companies, so check its terms.

**Does my video go to the cloud?**
FFmpeg and Whisper run on your computer. The transcript and the frames the agent looks at are sent to its service.

**Does this replace a video editor?**
Much of the rough work, yes. Taste, rhythm and deciding what to keep stay with a person.

## Next

- [Motion graphics: from brief to storyboard](guides/motion.en.md), the written companion to [part two of the series](https://youtu.be/qjVkFxXf6O0) (in Russian)

## More tools by the author

- [WASH](https://github.com/alexandercroft/wash) — removes GPS, metadata and C2PA from photos and videos on your Mac
- [Telegram media bot](https://github.com/alexandercroft/telegram-media-bot) — your own bot: a link in, a file or a transcript out
- [The TET](https://github.com/alexandercroft/the-tet) — downloads media from YouTube, Instagram, TikTok, Threads and Telegram
- [SCRIBE](https://github.com/alexandercroft/scribe) — turns audio and video into text locally on a Mac
- [FFMPEG Converter](https://github.com/alexandercroft/ffmpeg-converter) — converts media to MOV, MP3 or WAV
- [SCOUT](https://github.com/alexandercroft/scout) — collects a competitor's public content and builds a dossier

## Author

**Alexander Croft (Александр Крофт)** — blogger and teacher: Reels, personal brand and AI for content.

[alexandercroft.com](https://alexandercroft.com) · [YouTube](https://www.youtube.com/channel/UCBrvDDFaPYonf-a8apTNDpA) · [Telegram](https://t.me/alexandercroft1) · [Instagram](https://instagram.com/alexandercroft)

## License

[MIT](LICENSE). FFmpeg, Whisper, HyperFrames, Remotion and yt-dlp have their own licenses.
