# Template for timecoded changes

**English** · [Русский](changes.ru.md) · [Back to contents](../README.md)

An AI agent is good at fixing what you name precisely. It reads "make it more dynamic" in its own way. A time, what is wrong and what you want instead read the same way every time.

## Template

```text
Changes to file: [file name]

1. [0:35] — [now] → [what I want].
2. [0:48–0:52] — [now] → [what I want].
3. [everywhere] — [now] → [what I want].

I like this, do not touch it: [what exactly].
Leave everything else as it is. Save the new version as a separate file.
Before you start, repeat each change in one line. If something is unclear, ask.
When you finish, show frames before and after for each item.
```

## Bad and good

| Bad | Good |
|---|---|
| The captions feel off | 0:12 — the caption covers the mouth → move it below the chin |
| Make it more dynamic | 0:20–0:28 — one shot for 8 seconds → zoom in on the word "money" |
| The music gets in the way | Everywhere — the music competes with the voice → lower it under speech |
| Remove the extra stuff | 0:41 — "in fact" is said twice → cut the second one |

## Rules
- One change per item.
- Take the time from the player; seconds are enough.
- No more than 7–10 changes at a time. Meaning and cuts first, then graphics, then sound.
- If a change failed twice, do not repeat the same words. Give an example: a screenshot or a link to a video with a time.
- The same change comes up in every video? Ask the agent to write it into the project rules: `CLAUDE.md` or `AGENTS.md`.
