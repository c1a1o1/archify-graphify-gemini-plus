# GEMINI.md — Layered Architecture & Long-Context Discipline

1. Before reviewing or refactoring across directories, generate the layered map:
   `python3 scripts/archify_gemini_map.py mermaid .`
2. Feed a bounded architecture digest (`--max-tokens 4000`) instead of pasting raw generated folders or build artifacts.
3. Flag any reverse layer dependency (e.g., `storage` importing `api`) before writing edits.
4. Summarize proposed changes with file paths, impacted layers, and exact verification commands.
