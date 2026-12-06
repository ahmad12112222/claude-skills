# claude-skills

Skills in `.claude/skills/`: watch, learn-from-video, graphify.

- **graphify** needs its CLI. If `graphify` is not installed, run `pip install graphifyy` (two y's) before using the skill. Use it to map a folder (code, docs, PDFs, notes) into a knowledge graph (`/graphify <folder>`) and then query `graphify-out/graph.json` instead of re-reading files.
- **watch** needs `ffmpeg` and `yt-dlp` (`pip install yt-dlp`) for the local engine.
- New skills learned from videos go in `.claude/skills/<name>/`; commit and push them.
