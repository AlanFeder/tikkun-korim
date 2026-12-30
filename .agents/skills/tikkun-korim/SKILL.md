---
name: tikkun-korim
description: Create printable black-and-white Tikkun Korim Torah reading practice PDFs for a parashah, aliyah or pesukim, with aligned scroll lines, nekudot, trop, and enlarged shva na and kamatz katan. Use for leining sheets or requests to reuse this layout.
---

# Tikkun Korim

Resolve the passage using Jewish verse numbering. Ask only if the range or reading custom is materially ambiguous. Follow explicit changes to the defaults below.

## Prepare the reading

1. Obtain the pointed text from Sefaria's Miqra according to the Masorah (e.g. https://www.sefaria.org/api/texts/Genesis.37?context=0&commentary=0). Check the version, strip HTML and paragraph labels while preserving paseq, maqaf, meteg, accents and sof pasuq. Retain U+05C7 kamatz katan separately from U+05B8 kamatz gadol.
2. Match the words to the requested scroll, otherwise use Tikkun.io. Fetch https://codeload.github.com/akivajgordon/tikkun.io/zip/refs/heads/develop and read src/data/pages/torah/{column}.json in numeric order. Locate verse starts via verses (books 1–5) and inspect adjacent lines. Compare consonants to find exact boundaries, including starts mid-line and maqaf spanning rows. Keep paragraph gaps, partial rows, special layouts and blank rows. Verify ketiv against the scroll and handle qere separately. Record actual column and one-based line numbers. Disclose any approximate wrapping.
3. Review every simple shva in Hebrew reading order. Prefer a reliable edition explicitly identifying shva na. Otherwise apply traditional rules, checking word-initial positions, consecutive shvas, final pairs, strong dagesh, vowel length, stress, repeated letters and exceptions after initial shuruk with or without meteg. Check doubtful cases against a grammar or reading guide. Leave the shva of יהוה regular, including after maqaf. Exclude hataf vowels. Report rule-based judgments and material differences of custom honestly.

## Render and verify

Resolve `scripts/render.py`, `requirements.txt` and `assets/` from the directory containing this file. Write the input and output to the working project. Use absolute paths when running from a different folder.

Use the project's virtual environment if available (`.venv/bin/python` on macOS or Linux, `.venv\Scripts\python.exe` on Windows). Run `python "<skill-dir>/scripts/render.py" input.json output.pdf` (append `--orientation landscape` for landscape Letter). If dependencies are missing, install them in a project virtual environment with `python -m pip install -r "<skill-dir>/requirements.txt"` or run `uv run --no-project --with-requirements "<skill-dir>/requirements.txt" python "<skill-dir>/scripts/render.py" input.json output.pdf`. Use the bundled fonts and the uharfbuzz Python binding. See the license notices in `assets/`.

Build UTF-8 JSON like this fragment.

```json
{"title":"Bereishit 37:1","heading":"פרשת וישב","credit":"Miqra according to the Masorah via Sefaria · CC BY-SA","pages":[{"layout":"Tikkun.io · Column 42 / Line 29","rows":[{"text":"וַיֵּ֣שֶׁב יַעֲקֹ֔ב בְּאֶ֖רֶץ מְגוּרֵ֣י אָבִ֑יו בְּאֶ֖רֶץ כְּנָֽעַן׃","shva":"aaaa","width":0.86}]}]}
```

- Default to portrait US Letter (1–28 rows per page; 21 rows fits half a standard 42-line scroll column). For landscape US Letter (1–18 rows per page), set `"orientation": "landscape"` in the JSON or pass `--orientation landscape`. Use a short Latin title and unpointed Hebrew heading. Include actual attribution and layout source.
- Encode one a for na or n for nach per U+05B0, including n for the divine name. The renderer checks counts and draws the supplied classifications. Verify decisions independently.
- Set start from the right edge and width as fractions of the column. Use a list of fragments in one row for internal gaps, [] for a blank line. Override scroll only for verified consonantal differences. Adapt a temporary script copy for unusual glyphs or layouts as needed.
- Use crowned Shlomo Stam for unpointed Torah on the left. Use crownless Shlomo SemiStam for the Hebrew heading and the right column with full nekudot and trop. Enlarge only shva na and kamatz katan. Keep the four-symbol key, black ink and no underlines.
- Compare the assembled passage to the source, then rasterize and inspect every page for direction, line alignment, spacing, missing marks and collisions. Fix problems before delivering a printable PDF.
