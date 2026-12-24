# Motion graphics with AI: from brief to storyboard

**English** · [Русский](motion.ru.md) · [Back to contents](../README.md)

How to get an animated video from Claude Code or Codex that does not look like a template. This is the written companion to [my second video in the series](https://youtu.be/qjVkFxXf6O0) (in Russian).

**The main idea:** without a brief, AI makes something average. A plain font, familiar colors, the same animation everywhere. And it does not review its own result. So you need three things before the render — a brief, a style and a storyboard — and a review after it.

## Five steps

| Step | What you do | What the agent does |
|---|---|---|
| 1. Brief | Write what you want | Asks about what is missing |
| 2. Material | Give the voice, footage, logo, screenshots | Makes an inventory |
| 3. Style | Pick one of three or give a reference | Describes the style in words and frames |
| 4. Storyboard | Correct it and say "yes" | Shows still frames |
| 5. Render and review | Watch with sound | Builds, checks itself, fixes |

A change to the storyboard is one new frame. The same change after the render means rebuilding the video. So argue at step four, not at step five.

## Step 1. Brief

Fill it in and paste it into the chat. Leave blank what you do not know: the agent will ask.

```text
Video: [what it is about, in one sentence]
Viewer: [who they are and what they already know]
Main idea: [what they should remember]
What to do at the end: [subscribe, comment a word, nothing]
Platform and format: [Reels 9:16 / YouTube 16:9 / square]
Length: [seconds]
Voice: [my file / no voice]
Pace: [calm / medium / fast]
Must show: [product, number, screen, logo]
Must not: [colors, effects, topics]
```

## Step 2. Material

- Record the **voice** first: all movement is timed to it.
- **Real beats drawn.** A screen recording, a product photo or a document convinces more than an invented picture.
- Logo: SVG, or PNG with a transparent background.
- Font: as a file. Check that it has all the letters of your language.
- Say it directly: "If something is not in the material, do not invent it. Ask, or leave a blank."

## Step 3. Style

"Make it beautiful" is not a style. Describe it in six points:

| Point | What to decide | Example |
|---|---|---|
| Type | which font, where large, where small | bold condensed headlines, plain labels |
| Color | background, main, one accent | cream background, black text, red accent |
| Composition | where the main object is, how much air | one object per frame, a third of the screen empty |
| Movement | how things appear and stop | sharp start, soft stop |
| Camera | still, pushing in, flying | slow push-in, no rotation |
| Texture | smooth, paper, film, volume | grainy paper, cut-out edges |

Ask for three different styles, one frame each. Choosing by eye is easier than by words.

### How to take a style from someone else's video

Give the file or a link and paste:

```text
Analyze this video as a director. Extract frames: at least two per second, plus frames around every cut.
Describe: fonts, colors with codes, composition, length of each shot, how each element enters and leaves, camera movement, texture, sound.
Separately, list the 3–5 techniques that make it recognizable.
If something is not visible in the frames, say so. Do not guess.
```

Take the techniques, not the content: the script, characters, logos and pictures must be yours.

## Step 4. Storyboard

A storyboard is a table and still frames in the real style, before any animation.

| # | Time | Voice | On screen | Movement | How it becomes the next shot |
|---|---|---|---|---|---|
| 1 | 0:00–0:03 | "You spend three hours on this" | A large "3 hours" | the number grows from 0 to 3 | the number turns into a clock face |
| 2 | 0:03–0:06 | "It can take ten minutes" | Clock face, a hand | the hand runs backwards | the camera flies into the clock |

What to check before you say "yes":

- One idea per shot. Two ideas are two shots.
- The picture adds meaning instead of repeating the voice.
- Shots differ in scale: not ten identical cards in a row.
- Each shot is clear within a second.
- The text is readable on a phone.
- Each transition has a reason: an object, a shape or a movement continues in the next shot.

## Step 5. Render and review

First ask for 3–5 seconds of the hardest part. If the movement is good, build the whole video.

Then give the agent the role of a critic, preferably in a new chat, where it does not defend its own work.

```text
You are a strict art director. You did not make this video. Look at frames of the finished file: two per second and every join.
Compare it with the brief, the style and the storyboard. For each error: time, what is wrong, how to fix it.
Look for: text over text, elements outside the frame, unreadable captions, empty frames, jerky movement, mixed styles, typos, mismatch with the voice.
Do not praise. If there are no errors, say exactly what you checked.
```

Then go through the [review checklist](review.en.md) and send changes using the [template](changes.en.md).

## The whole prompt

```text
Make a motion graphics video following guides/motion.en.md. The brief is below.

[paste the brief]

Go step by step and do not skip ahead:
1. Ask your questions in one message, only about what is missing.
2. Make an inventory of the material. Do not invent what is not there.
3. Show three styles, one frame each. Wait for my choice.
4. Show the storyboard: the table and the frames. Wait for "yes".
5. Build 3–5 seconds of the hardest part. Wait for "yes".
6. Build the whole video, review it as a critic, fix it, and only then show it to me.
At the end, say what you checked, what you could not check and what I should listen to myself.
```

## What to build with

| Tool | When to use it |
|---|---|
| **HyperFrames** | graphics and text; video is built from HTML |
| **Remotion** | if you prefer React; it has its own license for companies |
| **Blender** | real 3D; slower and harder |

Installation is in the [install prompt](../prompts/install.en.md).

## FAQ

**Why do AI videos all look alike?**
Because the brief has no style. The model takes whatever is most common. The six points from step three fix that.

**Is a $20 subscription enough?**
It may be enough for a short video. A complex one takes several five-hour limits: when one runs out, wait and write "continue". Terms change, so check the current ones.

**Do I need to know how to edit?**
No, but a trained eye matters. Collect 3–5 videos you like and name what exactly is good in them.
