#!/usr/bin/env python3
"""Zero-dependency layered Mermaid flowchart TB and token-capped architecture digest CLI."""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

EXTS = {".py", ".js", ".ts", ".jsx", ".tsx"}
PY_IMP = re.compile(r"^\s*(?:from\s+([A-Za-z0-9_.]+)\s+import|import\s+([A-Za-z0-9_.]+))", re.M)
JS_IMP = re.compile(r"import\s+.*?from\s+['\"]([^'\"]+)['\"]", re.M)


def node_id(name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_]", "_", name)


def collect(root: Path):
    layers = defaultdict(list)
    mod_to_id = {}
    raw_edges = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.suffix not in EXTS:
            continue
        if any(part.startswith(".") or part in ("__pycache__", "node_modules") for part in p.parts):
            continue
        rel = p.relative_to(root)
        layer = rel.parts[0] if len(rel.parts) > 1 else "root"
        mod = rel.with_suffix("").as_posix()
        nid = node_id(mod)
        layers[layer].append((mod, nid, p))
        mod_to_id[mod] = nid
        mod_to_id[p.stem] = nid
        mod_to_id[mod.replace("/", ".")] = nid

    for layer, items in layers.items():
        for mod, nid, p in items:
            text = p.read_text(encoding="utf-8", errors="ignore")
            imps = [a or b for a, b in PY_IMP.findall(text)] if p.suffix == ".py" else JS_IMP.findall(text)
            for imp in imps:
                key = imp.lstrip(".").replace("./", "").replace("../", "")
                tail = key.split(".")[-1].split("/")[-1]
                target = mod_to_id.get(key) or mod_to_id.get(tail)
                if target and target != nid:
                    raw_edges.append((nid, target))
    edges = sorted(set(raw_edges))
    return layers, edges


def cmd_mermaid(args) -> int:
    layers, edges = collect(args.dir)
    lines = ["flowchart TB"]
    for layer in sorted(layers):
        lines.append(f'    subgraph {node_id(layer)}["{layer}"]')
        for mod, nid, _ in layers[layer]:
            lines.append(f'        {nid}["{mod}"]')
        lines.append("    end")
    for src, dst in edges:
        lines.append(f"    {src} --> {dst}")
    print("\n".join(lines))
    return 0


def cmd_digest(args) -> int:
    layers, edges = collect(args.dir)
    out = [
        f"# Architecture Digest — {args.dir.name}",
        "",
        f"- **Layers**: {len(layers)}",
        f"- **Internal edges**: {len(edges)}",
        "",
        "## Layers & Modules",
    ]
    for layer in sorted(layers):
        out.append(f"### `{layer}/` ({len(layers[layer])} files)")
        for mod, _, p in layers[layer]:
            ln = len(p.read_text(encoding="utf-8", errors="ignore").splitlines())
            out.append(f"- `{mod}` ({ln} lines)")
        out.append("")
    out.append("## Dependency Edges")
    for src, dst in edges:
        out.append(f"- `{src}` -> `{dst}`")
    text = "\n".join(out)
    max_chars = max(200, args.max_tokens * 4)
    if len(text) > max_chars:
        text = text[: max_chars - 24].rstrip() + "\n\n...(truncated to budget)"
    est_tokens = round(len(text) / 4, 1)
    text += f"\n\n<!-- est_tokens: {est_tokens} / {args.max_tokens} -->"
    print(text)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Layered Mermaid & architecture digest generator for Gemini CLI.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_m = sub.add_parser("mermaid")
    p_m.add_argument("dir", type=Path)
    p_m.set_defaults(fn=cmd_mermaid)
    p_d = sub.add_parser("digest")
    p_d.add_argument("dir", type=Path)
    p_d.add_argument("--max-tokens", type=int, default=4000)
    p_d.set_defaults(fn=cmd_digest)
    args = parser.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
