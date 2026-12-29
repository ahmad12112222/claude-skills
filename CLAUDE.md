# claude-skills

Skills in `.claude/skills/`: watch, learn-from-video, graphify, what-if-film.

- **graphify** needs its CLI. If `graphify` is not installed, run `pip install graphifyy` (two y's) before using the skill. Use it to map a folder (code, docs, PDFs, notes) into a knowledge graph (`/graphify <folder>`) and then query `graphify-out/graph.json` instead of re-reading files.
- **watch** needs `ffmpeg` and `yt-dlp` (`pip install yt-dlp`) for the local engine.
- New skills learned from videos go in `.claude/skills/<name>/`; commit and push them.
- **codex plugin** (openai/codex-plugin-cc) is enabled in `.claude/settings.json`. It needs the Codex CLI (`npm install -g @openai/codex`) and a ChatGPT login or OpenAI API key. Run `/codex:setup` to check.
