# claude-skills

Personal Claude Code skills. They live in `.claude/skills/`, so any Claude Code session opened on this repo picks them up automatically.

- **watch** — watch a video (link or file): frames + transcript. From [bradautomates/claude-video](https://github.com/bradautomates/claude-video) (MIT, see `.claude/skills/watch/LICENSE`).
- **graphify** — turn a folder (code, docs, PDFs, notes, videos) into a knowledge graph Claude can query instead of re-reading files. From [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) (Apache-2.0). Needs `pip install graphifyy`.
- **learn-from-video** — watch a tutorial and turn it into a new reusable skill saved in this repo.
- **what-if-film** — make a "What If You..." animated story film from code with Claude + Blender. Learned from [this video](https://www.youtube.com/watch?v=RLqEZrfC1AY).

## Plugins

- **codex** ([openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc)) — ask OpenAI's Codex to review code or take over a coding task. Turned on automatically by `.claude/settings.json`. First time: run `/codex:setup` and log in to ChatGPT.

Skills learned from videos go in `.claude/skills/<name>/` — commit and push them so they persist.

To use them on your own computer, copy the folders from `.claude/skills/` into `~/.claude/skills/`.
