# Self-hosted fonts

`src/assets/fonts/` holds four variable woff2 files cut to Latin + Polish:

| File | Source | Axes kept |
|---|---|---|
| newsreader-roman.woff2 | `Newsreader[opsz,wght].ttf` | wght 400–700, opsz 6–72 |
| newsreader-italic.woff2 | `Newsreader-Italic[opsz,wght].ttf` | wght 400–700, opsz 6–72 |
| albertsans-roman.woff2 | `AlbertSans[wght].ttf` | wght 400–800 |
| albertsans-italic.woff2 | `AlbertSans-Italic[wght].ttf` | wght 400–800 |

Sources: https://github.com/google/fonts (`ofl/newsreader`, `ofl/albertsans`). Both fonts are under the SIL Open Font License; the licence texts sit next to the font files.

The character set is printable ASCII, Latin-1, the Polish letters and common typographic punctuation („ ” – — … •). A character outside it falls back to the next font in the stack.

## Rebuild

```sh
python -m venv .venv
.venv/Scripts/python -m pip install fonttools brotli
# put the four source TTFs in one folder as Newsreader.ttf, Newsreader-Italic.ttf, AlbertSans.ttf, AlbertSans-Italic.ttf
.venv/Scripts/python scripts/fonts/subset-fonts.py <source-folder> src/assets/fonts
```

The fallback faces in `src/style.css` (`Newsreader Fallback`, `Albert Sans Fallback`) reshape Times New Roman and Arial to these fonts' size. Recompute their metrics if the source fonts change.
