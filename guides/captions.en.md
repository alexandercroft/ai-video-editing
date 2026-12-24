# Caption rules

**English** · [Русский](captions.ru.md) · [Back to contents](../README.md)

Rules for short, fast videos where captions follow the speech. Films and lectures have other norms: longer lines that stay on screen longer.

## How to split the text
- 1–3 words at a time.
- Keep articles, prepositions and conjunctions with the next word: "on the market", not "on" + "the market".
- Do not split names, numbers with units and set phrases: "20 dollars".
- A new sentence starts a new caption.

## How long to keep it
- A caption appears with the word, not before it.
- One word: at least 0.24 s. Two words: at least 0.32 s. That is 6 and 8 frames at 25 fps.
- If the speech is faster, merge words instead of speeding up the captions.
- No animation on a caption shorter than 0.2 s: viewers only see flicker.

## Where to put it
- Not on the face or mouth.
- Not at the bottom or right edge of a vertical video: the platform puts its description and buttons there.
- In the same place throughout. If the frame splits, captions move with the speaker.

## How it looks
- One font that has all the letters of your language.
- Contrast with the background: shadow, outline or a plate.
- Highlight one key word, not every second one.

## How to check
1. Read all captions in a row without the video. Typos and wrong words show up at once.
2. Check names, terms and numbers separately: Whisper gets them wrong most often.
3. Watch the video on a phone without sound.

## Prompt

```text
Make captions following guides/captions.en.md.
First show the whole text split into captions, with start times. List separately the names, terms and numbers you are not sure about.
After my "yes", show 3 frames: a light background, a dark background and the longest caption. Then do the whole video.
```
