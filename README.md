# Tikkun Korim · תיקון קוראים

Create printable Torah reading practice sheets with **Codex, Claude Code or Google Antigravity**. Practice from the unpointed scroll on the left and check the same line on the right with nekudot and trop. Enlarged shva na and kamatz katan stand out in black and white. Each PDF defaults to portrait US Letter and also supports landscape US Letter.

## Install with npx

Install [Node.js](https://nodejs.org/) and Git. This repository is private, so use a terminal where Git has access to `AlanFeder/tikkun-korim`. Run this command to make the skill available across your projects in all three tools.

```sh
npx skills add AlanFeder/tikkun-korim --skill tikkun-korim -a codex claude-code antigravity -g --copy -y
```

For a **single project**, open its root directory and run the command without `-g`.

```sh
npx skills add AlanFeder/tikkun-korim --skill tikkun-korim -a codex claude-code antigravity --copy -y
```

Keep only the tool names you want after `-a`. The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) copies the skill, renderer, font files and Python requirements. The `-y` option accepts installation prompts and can replace an existing copy. To review the selection first, omit `-y`.

The renderer uses Python 3.10 or later. With [uv](https://docs.astral.sh/uv/) available, the agent can load the Python packages on the first run. If you prefer pip, see [manual setup](#set-up-and-check-the-renderer).

## Ask for a practice sheet

Open a new session and try a prompt.

| Tool | Try this in chat | Personal install location |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `$tikkun-korim Make a PDF for Parshat Vayeshev.` | `~/.agents/skills/tikkun-korim/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/tikkun-korim Prepare the third aliyah of Vayeshev.` | `~/.claude/skills/tikkun-korim/` |
| [Antigravity](https://antigravity.google/docs/skills/) | `/tikkun-korim Make a practice sheet for Bereishit 37:1–4.` | `~/.gemini/config/skills/tikkun-korim/` |

You can also ask in plain language, for example “Use Tikkun Korim to prepare Genesis 39:19–23. Match my attached scroll and mark shva na.” Specify any local reading custom. Shva na decisions can vary by tradition.

The agent uses Jewish verse numbering, obtains the pointed text from Sefaria and matches it to Tikkun.io or your scroll. A new reading needs access to these sources or equivalent files you provide. The renderer takes prepared JSON and draws the PDF.

## Set up and check the renderer

For a personal install, you can run `python -m pip install -r "<installed-skill-folder>/requirements.txt"` in the Python environment your agent uses. Substitute the full path from the table above.

To try the included example, clone the repository and run the commands below from its root. You can also open this checkout directly in any of the three tools. Codex and Antigravity use the [shared skill](.agents/skills/tikkun-korim/SKILL.md). The [Claude Code entry point](.claude/skills/tikkun-korim/SKILL.md) refers to the same files.

```sh
git clone https://github.com/AlanFeder/tikkun-korim.git
cd tikkun-korim
```

The Python packages include the HarfBuzz binding, and the skill includes both Hebrew fonts. Run the example from the repository root. It uses the first three scroll lines of Vayeshev and works offline once the dependencies are installed.

### With uv

```sh
uv run --no-project --with-requirements requirements.txt python .agents/skills/tikkun-korim/scripts/render.py examples/vayeshev.json vayeshev-demo.pdf
```

### With Python and pip

On macOS or Linux, run the following commands.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python .agents/skills/tikkun-korim/scripts/render.py examples/vayeshev.json vayeshev-demo.pdf
```

On Windows, use PowerShell.

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe .agents\skills\tikkun-korim\scripts\render.py examples\vayeshev.json vayeshev-demo.pdf
```

Open `vayeshev-demo.pdf`. You should see one portrait page with three aligned rows and a four-symbol key. Portrait US Letter is the default (up to 28 rows per page); to render landscape US Letter (up to 18 rows per page), pass `--orientation landscape` or set `"orientation": "landscape"` in the JSON. For custom input, see the [sample JSON](examples/vayeshev.json) and [format and verification instructions](.agents/skills/tikkun-korim/SKILL.md#render-and-verify).

## Troubleshooting

- **GitHub authentication failed** — Check access with `git ls-remote https://github.com/AlanFeder/tikkun-korim.git HEAD`. If you use SSH, substitute `git@github.com:AlanFeder/tikkun-korim.git` for the repository name in the install command.
- **Skill missing from the picker** — Run `npx skills list -g` for a personal installation or `npx skills list` in the target project. For remote agents, install in the environment that runs the agent.
- **Missing Python package** — Run the sample command with the same Python executable the agent uses. Check that it can import `uharfbuzz`, `fontTools` and `reportlab`.
- **Unexpected line breaks** — Supply a photo or transcription of your scroll. The default follows Tikkun.io column and line numbering.

## Sources and font notices

- Pointed Hebrew in the example comes from *Miqra according to the Masorah* via Sefaria (CC BY-SA). [Sefaria text and version](https://www.sefaria.org/Genesis.37?lang=he)
- Default scroll line breaks use Tikkun.io. [Tikkun.io source repository](https://github.com/akivajgordon/tikkun.io)
- The bundled Shlomo Stam and Shlomo SemiStam fonts retain their font and layout notices. [Shlomo font license](.agents/skills/tikkun-korim/assets/OFL.txt) · [SemiStam notices](.agents/skills/tikkun-korim/assets/SemiStam-license.txt)
