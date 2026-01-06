"""
Render the Deedy resume from JSON data into a LaTeX (.xtx/.tex) file.

Usage:
  python generate.py --config config.json --out my_resume.tex
  python generate.py --compile  # also runs xelatex after rendering

If --out is omitted, the script will prompt for the output file name.
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

import config as cfg


def latex_escape(value: str) -> str:
    """Minimal LaTeX escaping for user-provided text."""
    replace = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replace.get(ch, ch) for ch in str(value))


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def render_resume(data: dict, template_path: Path) -> str:
    env = Environment(
        loader=FileSystemLoader(template_path.parent),
        undefined=StrictUndefined,
        autoescape=False,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["latex"] = latex_escape
    template = env.get_template(template_path.name)
    return template.render(**data)


def write_output(content: str, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")


def compile_xelatex(tex_path: Path) -> int:
    """Run xelatex once to produce a PDF next to the rendered tex file."""
    cmd = ["xelatex", "-interaction=nonstopmode", tex_path.name]
    print(f"Running: {' '.join(cmd)} (cwd={tex_path.parent})")
    proc = subprocess.run(cmd, cwd=tex_path.parent)
    return proc.returncode


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Generate Deedy resume from JSON data.")
    parser.add_argument("--config", default=str(cfg.CONFIG_JSON_PATH), help="Path to JSON config.")
    parser.add_argument("--template", default=str(cfg.TEMPLATE_PATH), help="Path to Jinja template (.xtx/.tex).")
    parser.add_argument("--out", help="Output file (.xtx/.tex). If omitted, you will be prompted.")
    parser.add_argument(
        "--compile",
        action="store_true",
        default=cfg.DEFAULT_COMPILE,
        help="Also run xelatex after rendering.",
    )
    args = parser.parse_args(argv)

    config_path = Path(args.config).expanduser().resolve()
    template_path = Path(args.template).expanduser().resolve()

    if not config_path.is_file():
        print(f"Config not found: {config_path}")
        return 1
    if not template_path.is_file():
        print(f"Template not found: {template_path}")
        return 1

    output_path = args.out
    if not output_path:
        output_path = input("Output file name (e.g., my_resume.tex): ").strip()
    if not output_path:
        print("No output filename provided.")
        return 1
    out_path = Path(output_path).expanduser()
    if not out_path.is_absolute():
        out_path = (cfg.OUTPUT_DIR / out_path).resolve()

    data = load_json(config_path)
    rendered = render_resume(data, template_path)
    write_output(rendered, out_path)
    print(f"Wrote {out_path}")

    if args.compile:
        code = compile_xelatex(out_path)
        if code != 0:
            print("xelatex failed; check the log output above.")
            return code
        print("Compilation completed.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

