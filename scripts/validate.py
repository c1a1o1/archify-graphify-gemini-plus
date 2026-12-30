#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLI = ROOT / "scripts" / "archify_gemini_map.py"
SVC = ROOT / "tests" / "sample_service"

r_m = subprocess.run([sys.executable, str(CLI), "mermaid", str(SVC)], capture_output=True, text=True)
assert r_m.returncode == 0, r_m.stderr
assert "flowchart TB" in r_m.stdout
assert "subgraph api" in r_m.stdout and "subgraph core" in r_m.stdout and "subgraph storage" in r_m.stdout
assert "-->" in r_m.stdout

r_d = subprocess.run([sys.executable, str(CLI), "digest", str(SVC), "--max-tokens", "4000"], capture_output=True, text=True)
assert r_d.returncode == 0, r_d.stderr
assert "# Architecture Digest" in r_d.stdout and "est_tokens:" in r_d.stdout

assert (ROOT / ".gemini" / "commands" / "arch-review.toml").is_file()
readme = (ROOT / "README.md").read_text(encoding="utf-8")
for forbidden in ["freeclaudeskills.top", "freecodexskills.top", "agentusecases.top"]:
    assert forbidden not in readme, f"Forbidden cross-site link: {forbidden}"
assert "> **More in this category:**" in readme
assert "freegeminiskills.top/category/long-context-repo" in readme
print("VALIDATE_OK: archify-graphify-gemini-plus")
