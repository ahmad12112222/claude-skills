# Rendering a part on Google Colab
Two files go to the user: the notebook (made once by `make_notebook.py`) and a zip per part, `inky_film_<part>.zip`, holding `film/loose` (code, `tex/`, `vo4/`, sound.flac, film.json) and `film/lie/phr.json`.
- `film.json`: title, file, sound, crf, `whip` shots, `test` shots, `people` to sculpt first, `shots` (name, script, frames, weight).
- Bodies are rebuilt from code on Colab (byte-identical with the pinned library versions), so leave `bodies/` out.
- Pack every `tex/` file, also the generated `w_*` ones: some shots borrow a picture made by another place.
- Always start every shot once from a clean copy before sending.
- Drawing (GL) is about half of a frame; the rest is processor work on one core per shot. Core count matters as much as the card.
- Not tried on a real NVIDIA card from here: `run.py` ignores settings a driver has optimised away, and step 2 says so if the card isn't used.
