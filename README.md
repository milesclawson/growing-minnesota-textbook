# Growing Minnesota: Agriculture & Sustainability

[![MkDocs](https://img.shields.io/badge/Made%20with-MkDocs-526CFE?logo=materialformkdocs)](https://www.mkdocs.org/)
[![GitHub Pages](https://img.shields.io/badge/View%20on-GitHub%20Pages-blue?logo=github)](https://milesclawson.github.io/growing-minnesota-textbook/)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

A one-semester agriculture and sustainability elective for grades 7 and 8, built around a school greenhouse. It leads into Earth/Space Science, Intro to Foods, Whole Foods and Nutrition, TriDistrict CAPS Natural Resources, Sustainability & Food Systems, and AP Environmental Science.

**Live site:** https://milesclawson.github.io/growing-minnesota-textbook/

## What is here

- **Student lessons** with launch, learn, do, and check sections.
- **Teacher guide** with pacing for a fall and a spring version, meeting-by-meeting plans, answer keys, safety rules, and supplies.
- **Downloads** for each unit: student workbook (.docx), teacher slides (.pptx), and Canvas quiz (.zip).
- **Interactive tools:** a planting calendar and a soil jar test calculator.
- **Mascot:** Wren the red wiggler worm.

## Planning assumptions

Every-other-day schedule, an unheated greenhouse, no kitchen, and grades 7 and 8 together.

## Status

| Unit | Title | Status |
|---|---|---|
| 1 | Soil, Seeds & the Planting Calendar | Ready |
| 2 | How Plants Work | Planned |
| 3 | Field to Plate | Planned |
| 4 | The Greenhouse as a System | Planned |
| 5 | Sustainability Design Challenge | Planned |

## Build

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install mkdocs mkdocs-material
mkdocs build --strict
```

## Regenerating a unit

Unit content lives in `tools/units/`. One data file produces the lesson pages, teacher guide, workbook, and slide deck.

```bash
python3 tools/build_site.py unit1
python3 tools/build_workbook.py unit1
python3 tools/build_slides.py unit1
```

## License

CC BY-NC-SA 4.0. Copyright 2026 Miles Lawson.
