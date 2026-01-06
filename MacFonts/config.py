"""
Default configuration for the resume generator.

Users can edit these paths or toggle options here instead of touching the
generator logic. All paths are resolved relative to this file.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Default data and template locations
CONFIG_JSON_PATH = BASE_DIR / "config.json"
TEMPLATE_PATH = BASE_DIR / "deedy_resume_template.xtx"

# Where generated .xtx/.tex (and optional PDF) files will be written.
OUTPUT_DIR = BASE_DIR

# If True, generate.py will run xelatex after rendering when --compile is used
DEFAULT_COMPILE = False

