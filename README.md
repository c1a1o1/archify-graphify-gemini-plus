# Archify + Graphify Gemini Plus

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freegeminiskills.top-4f46e5)](https://www.freegeminiskills.top)

**Archify + Graphify Gemini Plus** is an independent, MIT-licensed companion starter pack for **Gemini CLI** that pairs **layered architecture diagrams** (Mermaid `flowchart TB`) with **token-budgeted repository digests** so Gemini's long context stays focused on real module boundaries.

> **Independent Companion Notice**: This repository is **not** affiliated with or endorsed by `tt-a1i/archify`, `Graphify-Labs/graphify`, or `google-gemini/gemini-cli`. It provides original `GEMINI.md` rules, a custom TOML command, and a zero-dependency Python architecture mapper.

## Why Combine Them?

| Dimension | Archify alone | Graphify alone | **Archify + Graphify Gemini Plus** |
|---|---|---|---|
| Architecture view | Diagram prompt only | Flat node graph | Layered Mermaid `flowchart TB` grouped by top-level directory |
| Long-context onboarding | Paste whole repo | Raw JSON edges | Structured `ARCHITECTURE.md` digest capped by `--max-tokens` |
| Gemini CLI workflow | Manual chat | External CLI | Drop-in `GEMINI.md` + `/arch-review` TOML command |
| Verification | Visual guesswork | Manual scripts | Offline `python3 scripts/validate.py` self-test |

## Quick Install (Gemini CLI)

```bash
git clone https://github.com/c1a1o1/archify-graphify-gemini-plus.git
cd archify-graphify-gemini-plus
python3 scripts/validate.py
```

Copy `GEMINI.md` to your project root and `.gemini/commands/arch-review.toml` to `~/.gemini/commands/` (or `.gemini/commands/`).

### Generate Layered Mermaid & Repo Digest

```bash
python3 scripts/archify_gemini_map.py mermaid tests/sample_service
python3 scripts/archify_gemini_map.py digest tests/sample_service --max-tokens 4000
```

> **More in this category:** Browse **113+ free Long-Context & Repo Gemini skills** (862+ total in the directory) on [Free Gemini Skills](https://www.freegeminiskills.top/category/long-context-repo).

## Included Files

- `GEMINI.md` — Architecture-first instructions for Gemini CLI long-context sessions.
- `.gemini/commands/arch-review.toml` — Custom `/arch-review` Gemini CLI slash command.
- `scripts/archify_gemini_map.py` — Zero-dependency Python CLI emitting layered Mermaid `flowchart TB` diagrams and token-capped Markdown architecture digests.
- `tests/sample_service/` — Layered 3-directory sample fixture (`api/`, `core/`, `storage/`).
- `scripts/validate.py` — Offline self-test validating Mermaid output, digest token cap, TOML presence, and zero stray links.

## Verify

```bash
python3 scripts/validate.py
```

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Gemini Skills — archify-graphify-gemini-plus](https://www.freegeminiskills.top/tool/archify-graphify-gemini-plus)
- **CLI Tool Entry**: [Archify Gemini Map CLI](https://www.freegeminiskills.top/tool/archify-gemini-map-cli)
- **Browse Category**: [Long-Context & Repo on Free Gemini Skills](https://www.freegeminiskills.top/category/long-context-repo)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freegeminiskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Gemini Skills](https://www.freegeminiskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freegeminiskills.top/submit) · [Custom engineering & integrations](https://www.freegeminiskills.top/custom-dev)
