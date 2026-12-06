---
name: learn-from-video
description: Turn a video (YouTube/URL or local file) into a reusable Claude Code skill. Use when the user says "learn this", "make a skill from this video", "teach yourself from this video", or gives a tutorial/how-to video and wants Claude to be able to DO the method later, not just summarize it. Uses the watch skill to see and hear the video, then writes a SKILL.md capturing the method.
allowed-tools: Bash, Read, Write, Edit, Glob, AskUserQuestion
---

# Learn a skill from a video

Goal: the user should end up with a skill that lets a future Claude session *perform* what the video teaches, without rewatching it.

## 1. Watch the video properly

Use the `watch` skill (its `SKILL.md` sits in `../watch/` next to this folder; follow its setup rules). Ask for **transcript + frames** detail, not a summary:
- Prefer `balanced` detail with the local engine, or the Gemini engine with a question like: "List every step, setting, number, tool, screen, rule of thumb, warning and example shown or said, with timestamps."
- Look at the frames for things only shown on screen: menus clicked, settings, formulas, spreadsheet columns, filters, URLs, numbers.
- For long videos, work chapter by chapter so nothing is dropped.

## 2. Extract the method (not a summary)

Write down, from the evidence only:
- **Outcome**: what the method achieves, and when to use it.
- **Inputs / tools needed**: apps, accounts, data, budget.
- **Steps**: numbered, concrete, in order, with exact settings/thresholds/numbers.
- **Decision rules**: "if X then Y", criteria, red flags, pass/fail checks.
- **Mistakes & warnings** the presenter mentions.
- **Worked example** from the video, if any.
- **Claims to verify**: anything outdated, region-specific, risky, or that sounds like hype. Mark them; don't present them as fact.

Do not invent steps the video doesn't show. If a step is unclear, say so in the skill.

## 3. Check with the user

Show a short outline (outcome, steps, rules) and ask:
- a skill name (kebab-case), and
- whether to merge it into an existing skill they already have on the same topic,
- anything they want adjusted to their own setup (e.g. marketplace, budget, tools).

Skip the questions if the user already said "just do it".

## 4. Write the skill

Default location: if the session has the user's `claude-skills` repo, save to `.claude/skills/<name>/SKILL.md` in that repo, then commit and push so it persists. Otherwise use `~/.claude/skills/<name>/SKILL.md`.

Template:

```markdown
---
name: <name>
description: <what it does + WHEN to use it, with trigger phrases the user would type>
---

# <Title>

Learned from: <video title> — <url> (watched <date>)

## When to use
## What you need
## Steps
1. ...
## Rules & thresholds
## Common mistakes
## Example
## Unverified / check before relying on
```

Put long reference material (full checklists, tables, transcript excerpts with timestamps) in `reference.md` beside it and link to it from SKILL.md, so SKILL.md stays short.

## 5. Merge, don't duplicate

If a skill on the same topic already exists, read it and add the new video's steps/rules into it, noting the extra source. Flag contradictions between videos instead of silently picking one.

## 6. Finish

Tell the user the skill's name and path, give a 3-line summary of what Claude can now do, and how to trigger it (e.g. "ask: use <name> on this product"). Remind them that in a cloud session the skill must be committed to a repo (or copied to their computer) to persist.
