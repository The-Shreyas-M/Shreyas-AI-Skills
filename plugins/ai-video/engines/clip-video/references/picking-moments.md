# How to pick the best moments

You are the editor. The scripts do the mechanical work; **this judgment is the product**.
Read the whole transcript once before choosing anything.

## What a good short is
A good short is **one self-contained idea** that a stranger can understand with zero context.
It **opens on a hook**, every line after it continues that story, and it **ends on a payoff**.

- **Length:** 25–60 s of speech is the sweet spot (hard limits 15–90 s). Shorter is better than padded.
- **The hook lands in the first 1–3 seconds**, so start on the hook line itself, never on a warm-up
  ("So, um, yeah, the thing is…").
- **One idea per short.** If a moment needs two ideas, it's two shorts or neither.

## Hook types (the first line must be one of these)
1. **Contrarian or negative claim**: "Most advice about X is wrong." / "Stop doing X."
2. **A question the viewer already asks themselves**: "Why do some people get rich and others don't?"
3. **A surprising fact or number**: a concrete figure, an unexpected result.
4. **A story opener**: "When I was 23, I had $1,000 to my name…"
5. **Desire + obstacle**: "If you want X, the thing stopping you is Y."
6. **Relatable situation + reframe**: something everyone does, seen in a new way.

A hook does two jobs: it **opens a curiosity gap** ("I need to hear the answer"), and it **signals
relevance** ("this is for me"). When several hooks compete, pick the one with the widest curiosity
gap whose **payoff exists inside the same clip**. A hook you can't resolve within the clip is the wrong hook.

## Story shape (flexible)
hook → contrast or stakes ("but…") → explanation, proof or story → escalation → **payoff**
(the lesson, the answer or the outcome). The last line must feel like an ending: a conclusion, a
punchline, a rule or a call to action. Never end mid-thought, on "and…", or on a setup.

**Ending traps** (both happened in testing):
- **A line break is not a sentence end.** Transcript lines can break inside a long sentence, so
  check that your last word really finishes the sentence (`run.py find` shows what follows).
- **Don't end on a filler restatement.** If the strongest line is followed by a weaker "so it's
  really that…" line that leads into the next thought, end on the strong line. The last thing the
  viewer hears should be the punchline, not a bridge.

## What to leave out
- Warm-ups, "as I said earlier", references to things outside the clip ("like the guy I mentioned").
- Ads, sponsor reads, "like and subscribe", housekeeping, inside jokes, cross-talk.
- Tangents, even good ones. Jump to the line that sums up the lesson.
- Retakes and false starts. With repeated takes, use the best (usually the last) complete one.

## Continuous first, splice only when it clearly wins
- **Default: one continuous range.** It always sounds natural.
- You may join **2–3 ranges** from the same video only when it clearly makes a better short. The
  usual case is a strong hook line from later in the video placed first, followed by the
  explanation. Each joined piece must be whole sentences, and together they must read naturally.
  Never build a sentence the speaker didn't say.
- Ranges of different clips must not overlap.

## How many
Usually **3–8 clips** per video (about one per 4–8 minutes of strong content). Quality over count:
3 great clips beat 8 average ones. If nothing is clip-worthy, say so.

## Scoring (0–99)
Find more candidates than you need (about twice), score each, then keep the best.
Score three things, each anchored to words you can quote from the transcript:

| | 90+ | 70 | 50 | under 40 |
|---|---|---|---|---|
| **hook** (first 3 s) | this line alone stops a stranger: bold claim, specific number, conflict, or a question they need answered | clear and relevant, but ordinary | slow, generic or needs context | starts mid-thought or on filler |
| **flow** | one idea, tight, no detours, clean payoff | one slow patch | rambles, weak payoff | cuts off or depends on context |
| **value** | a surprising insight, number, story payoff or laugh someone would share | useful but familiar | vague | no takeaway |

`score` is your overall judgement, hook weighted most, then value, then flow.

**Calibrate.** Honest clips average 55–70. A 90+ needs hook, flow and value all at 85+, and at most
one clip per video gets there. Spread the scores; do not hand out round "safe" numbers. Break ties on
emotional energy, a screenshot-worthy line, and the speaker being on camera. Put the best clip first.

For each clip name its **weakness** in one line. If the weakness is the hook or the ending, fix the
range now rather than noting it.

## Second pass: review as a senior editor
Picking and judging in one go flatters your own picks. Before cutting, re-read each chosen range
as someone who did not choose it and is scrolling past:
- **Start:** is there a stronger line in the first few sentences? Start there.
- **End:** does it stop on the payoff? Trim whatever follows it.
- **Hook title:** draft 3 (curiosity, bold claim, payoff first) and keep the one that adds to the
  spoken first line instead of repeating it. It becomes `hook_text`.
- **Replace or drop** a clip that still scores under 55.
Change `clips.json`, then run `cut --check`.

## Hook title (`hook_text`)
The card shown on screen for the first 3 seconds, read with the sound off.
- At most 8 words; specific beats clever ("I lost $500 in one day", not "A big mistake").
- It promises only what the clip delivers, and states nothing the speaker did not.

## Posting copy (`platforms`)
Write it per platform, in the speaker's language:
- `tiktok`, `reels`: a first line that works on its own, then 3–5 specific hashtags.
- `shorts`: a title under 70 characters and one description line.
- `linkedin` (2–4 sentences) and `x` (under 260 characters): only when the user posts there.

## Timestamps
- Use the `[start-end]` seconds from `transcript.txt`. Start at the **start** of the hook line and
  end at the **end** of the payoff line.
- Times don't need to be perfect: the cutter snaps them to whole words and adds natural handles.
  Never cut inside a sentence, though.

## clips.json format
Write `output/<project>/clips.json`:

```json
{
  "clips": [
    {
      "id": 1,
      "title": "Why Hard Work Isn't Enough",
      "hook": "Exact first line of the clip",
      "ranges": [[123.4, 171.9]],
      "score": 78,
      "scores": {"hook": 82, "flow": 76, "value": 71},
      "weakness": "Payoff takes a few seconds to arrive",
      "hook_text": "Why hard work keeps you broke",
      "hook_type": "contrarian",
      "why": "One sentence: why this works as a standalone short",
      "emphasis": ["broke", "ten", "million"],
      "caption": "Ready-to-post caption for TikTok/Reels/Shorts, 1-2 lines + 3-5 hashtags",
      "platforms": {"tiktok": "...", "reels": "...", "shorts": "title | description"}
    }
  ]
}
```

- `title`: 3–7 words, a curiosity-driven name (used for the file name and as a posting title).
- `emphasis`: 2–6 single words that carry the meaning (numbers, money, strong verbs, the key
  noun). They stay highlighted in the brand colour in the captions. Use the exact word as spoken.
- `hook_text`: see above. Without it no title card is drawn.
- `tighten`: add `false` to keep this clip's pauses (a dramatic beat, comic timing).
- `ranges`: one `[start, end]` pair, or 2–3 pairs for a splice (they play in the listed order).

## Quality checklist (run it before you write the file)
- [ ] Would a stranger understand it with zero context?
- [ ] Is the first line a real hook, with no warm-up?
- [ ] Does it end on a payoff, not mid-thought?
- [ ] Is it 15–90 s (ideally 25–60 s)?
- [ ] One idea only, with nothing that refers outside the clip?
- [ ] No ads, housekeeping or retakes?
- [ ] No overlap with another clip?
- [ ] Scored with a quote behind each number, reviewed a second time, `hook_text` written?
