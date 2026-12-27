---
name: tikkun-korim
description: Make printable Tikkun Korim PDFs for Torah reading practice. Use for leining a parashah, aliyah or verse range with matching scroll lines, vowels and trop.
argument-hint: "[parashah, aliyah or verse range]"
---

Read and follow the shared [Tikkun Korim instructions](../../../.agents/skills/tikkun-korim/SKILL.md) for the user's request. Resolve this link from `${CLAUDE_SKILL_DIR}`, even when the session starts in a subdirectory.

Use the directory containing the shared instructions as the skill root for the renderer, fonts and dependencies. Return the verified PDF to the user.

Requested passage and preferences: $ARGUMENTS
