# Deedy Resume – JSON/Jinja Workflow Guide

This guide explains how to set up dependencies, fill the JSON config, and render the Deedy resume using the Jinja-templated XeLaTeX files in `MacFonts/`.

## Prerequisites
- Python 3.8+.
- XeLaTeX installed and on PATH (for `--compile` option).
- Python deps from `requirements.txt`.

## Key Files
- `MacFonts/config.json` — all resume data and section definitions (user-editable).
- `MacFonts/deedy_resume_template.xtx` — Jinja-templated XeLaTeX.
- `MacFonts/generate.py` — renders template with JSON data; can optionally compile.
- `MacFonts/config.py` — default paths and flags (rarely touched).

## Quick Start
### 1) Create and activate a virtual environment (recommended)
```bash
cd /Users/rickursion/projects/personal/Deedy-Resume
python3 -m venv .venv
source .venv/bin/activate  # on macOS/Linux
# .\.venv\Scripts\activate  # on Windows PowerShell
```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

### 3) Render / compile
```bash
cd /Users/rickursion/projects/personal/Deedy-Resume
python MacFonts/generate.py \
  --config MacFonts/config.json \
  --template MacFonts/deedy_resume_template.xtx \
  --out MacFonts/my_resume.tex

# Render and compile to PDF (requires XeLaTeX)
python MacFonts/generate.py \
  --config MacFonts/config.json \
  --template MacFonts/deedy_resume_template.xtx \
  --out MacFonts/my_resume.tex \
  --compile
```

If `--out` is omitted, you will be prompted for an output filename.

## JSON Structure Overview (`config.json`)
Top-level keys:
- `personal`: name and contact line.
- `sections`: array of sections with layout/type metadata and content.

### personal
```json
"personal": {
  "first": "Debarghya",
  "last": "Das",
  "contacts": [
    { "href": "http://example.com", "text": "example.com" },
    { "href": "mailto:you@example.com", "text": "you@example.com" },
    { "text": "555-123-4567" }
  ]
}
```
Contacts render in order, separated by `|`. `href` is optional (plain text if omitted).

### sections (layout-driven)
Each section has:
- `id`: identifier (not rendered).
- `title`: section heading (renders in LaTeX).
- `position`: `"left"` or `"right"` column.
- `type`: layout renderer (see below).
- Content fields vary by `type`.

#### Supported `type` values
1) `entry_list` — For items with titles, optional subtitles, dates, bullets/summary.
   - Fields per item: `school` or `company` or `name` (heading), `degree`/`title`/`role` (subtitle), `start`, `end`, `location`, optional `details` (array of lines), optional `summary` (single paragraph), optional `bullets` (array).
2) `link_list` — For labeled links.
   - Fields per item: `label`, `url`, `text`.
3) `grouped_list` — For grouped flat lists (e.g., coursework).
   - Each group: `title`, `courses` (array of strings).
4) `grouped_lines` — For grouped labeled lines (e.g., skills with proficiency buckets).
   - Each group: `title`, `lines` (array of `{ "label": "...", "items": [ ... ] }`).
5) `table` — For simple 3-column tables (e.g., awards).
   - Rows: `{ "year": "...", "result": "...", "description": "..." }`.
6) `bibliography` — For publications via BibTeX.
   - Fields: `bibfile` (no extension), `include_all` (bool, adds `\nocite{*}` when true).

### Example Section Snippets
#### entry_list (Education)
```json
{
  "id": "education",
  "title": "Education",
  "position": "left",
  "type": "entry_list",
  "items": [
    {
      "school": "Cornell University",
      "degree": "MEng in Computer Science",
      "start": "Jan 2014",
      "end": "Dec 2014",
      "location": "Ithaca, NY",
      "details": []
    }
  ]
}
```

#### link_list (Links)
```json
{
  "id": "links",
  "title": "Links",
  "position": "left",
  "type": "link_list",
  "items": [
    { "label": "Github", "url": "https://github.com/you", "text": "you" }
  ]
}
```

#### grouped_list (Coursework)
```json
{
  "id": "coursework",
  "title": "Coursework",
  "position": "left",
  "type": "grouped_list",
  "groups": [
    { "title": "Graduate", "courses": ["Advanced ML", "Distributed Systems"] },
    { "title": "Undergraduate", "courses": ["OS", "Algorithms"] }
  ]
}
```

#### grouped_lines (Skills)
```json
{
  "id": "skills",
  "title": "Skills",
  "position": "left",
  "type": "grouped_lines",
  "groups": [
    {
      "title": "Programming",
      "lines": [
        { "label": "Over 5000 lines:", "items": ["Python", "Java"] },
        { "label": "Familiar:", "items": ["Go", "Rust"] }
      ]
    }
  ]
}
```

#### table (Awards)
```json
{
  "id": "awards",
  "title": "Awards",
  "position": "right",
  "type": "table",
  "rows": [
    { "year": "2024", "result": "1st/50", "description": "Hackathon Winner" }
  ]
}
```

#### bibliography (Publications)
```json
{
  "id": "publications",
  "title": "Publications",
  "position": "right",
  "type": "bibliography",
  "bibfile": "publications",
  "include_all": true
}
```

## Rendering & Compilation
- Rendering produces `.tex/.xtx` at the path you specify with `--out`.
- Add `--compile` to run `xelatex` once and emit a PDF next to the output file.
- `config.py` holds defaults for paths and compile flag; override via CLI flags as shown.

## Tips
- Special characters: user-provided text is LaTeX-escaped by `generate.py`, but if you deliberately need raw LaTeX (e.g., `\LaTeX` in skills), include it directly as shown in the sample JSON.
- Dates: provide `start` and `end`; the template shows both (`start -- end`). If one is missing, it renders the other.
- Columns: move any section between columns by changing `position` to `"left"` or `"right"`.
- Section titles: editable per section via the `title` field—no code changes required.

