# Install prompt

**English** · [Русский](install.ru.md)

Paste the text below into Claude Code or Codex.

```text
Set up my computer for video editing. Keep it short and avoid jargon.

First detect the system: Apple Silicon Mac, Intel Mac or Windows. Check what is already installed and do not reinstall what works.

Install what is missing:
1. FFmpeg with ffprobe, to cut and export video.
2. Python 3.10 or newer and Node.js 22 or newer.
3. Whisper in its own virtual environment: mlx-whisper on Apple Silicon, faster-whisper on Intel and Windows.
4. yt-dlp, to download reference videos.
5. HyperFrames (npm package hyperframes) and the browser it renders with.

Use Homebrew on a Mac and winget on Windows. Turn off HyperFrames telemetry: HYPERFRAMES_NO_TELEMETRY=1.

Rules:
- Before each step, say in one line what you are installing and why.
- After each step, check the program with a command, not by the installer's message.
- I type passwords myself in the terminal. Do not ask for them in chat.
- Do not use sudo with npm. Do not delete anything.
- Before any download over 1 GB, tell me the size and ask.

Then ask where to create the "Editing" folder and make these inside it: Source, References, Assets, Work, Done.

Finally, create a two-second test video, check that FFmpeg can read it, and delete only that file. Show a table: what is installed, which version, what failed and why.
```
