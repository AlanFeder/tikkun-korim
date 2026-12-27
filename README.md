# Tikkun Korim

A Codex skill for creating printable Torah reading practice sheets (תיקון קוראים). The PDF pairs the unpointed scroll text on the left with the same lines on the right, with nekudot, trop, enlarged shva na and enlarged kamatz katan. Pages are black and white on landscape US Letter.

## Set up

Clone this repository and open it in Codex. Codex discovers the skill in [`.agents/skills/tikkun-korim`](.agents/skills/tikkun-korim/SKILL.md). To use it across projects, copy that entire folder into `~/.agents/skills/`.

The renderer runs on Linux and needs Python 3 and HarfBuzz (`libharfbuzz.so.0`). On Debian, Ubuntu, or Ubuntu under WSL, run these commands from the repository root.

```bash
sudo apt-get install libharfbuzz0b python3-venv poppler-utils
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Use the same Python environment for rendering in Codex. Poppler provides `pdftoppm` for checking the PDF visually.

## Request a practice sheet

Select **Tikkun Korim** in the skill picker or use `$tikkun-korim` in Codex. Try one of these prompts.

- `$tikkun-korim Make a PDF for Parshat Vayeshev.`
- `$tikkun-korim Prepare the third aliyah of Vayeshev.`
- `$tikkun-korim Make a practice sheet for Bereishit 37:1–4. Follow the line breaks in my attached scroll reference.`

The skill uses Jewish verse numbering. By default it prepares the pointed text from Sefaria and matches the scroll lines to Tikkun.io. For a specific scroll or reading custom, include your reference in the prompt. Shva na judgments may vary by tradition.

## Render the example

The included JSON is ready to render and requires no network access.

```bash
python3 .agents/skills/tikkun-korim/scripts/render.py examples/vayeshev.json vayeshev-demo.pdf
pdftoppm -r 150 -png vayeshev-demo.pdf vayeshev-demo
```

Open the PDF or its PNG preview to check the layout before printing. The Python renderer takes prepared JSON. The skill guides Codex through obtaining the text, matching the scroll, and marking shva na. See the [input format and verification steps](.agents/skills/tikkun-korim/SKILL.md#render-and-verify) to prepare your own file.

## Sources and font notices

- Pointed Hebrew in the example comes from *Miqra according to the Masorah* via Sefaria (CC BY-SA). [Sefaria text and version](https://www.sefaria.org/Genesis.37?lang=he)
- Default scroll line breaks use Tikkun.io. [Tikkun.io source repository](https://github.com/akivajgordon/tikkun.io)
- The bundled Shlomo Stam and Shlomo SemiStam fonts retain their font and layout notices. [Shlomo font license](.agents/skills/tikkun-korim/assets/OFL.txt) · [SemiStam notices](.agents/skills/tikkun-korim/assets/SemiStam-license.txt)
