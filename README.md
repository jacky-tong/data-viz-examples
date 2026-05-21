# Viz Toolkit

> A collection of data visualization examples powered by **Python** and **Matplotlib**.

Generate 5 different charts from the command line — display on screen or save as high-resolution PNG files.

## Charts Preview

| Study Hours | Student Marks |
|:---:|:---:|
| ![study_hours](images/study_hours.png) | ![student_marks](images/student_marks.png) |

| Monthly Sales | Electricity Bill | COVID-19 Cases |
|:---:|:---:|:---:|
| ![monthly_sales](images/monthly_sales.png) | ![electricity_bill](images/electricity_bill.png) | ![covid_cases](images/covid_cases.png) |

## Features

- **5 chart types** — from study tracking to COVID case trends
- **CLI control** — pick a single chart or generate all at once
- **Export ready** — save charts as 150 DPI PNG files
- **Minimal dependencies** — only needs Matplotlib

## Quick Start

```bash
# 1. Install the dependency
pip install matplotlib

# 2. Show all charts on screen
python viz_toolkit.py

# 3. Show a specific chart
python viz_toolkit.py --chart covid

# 4. Save all charts as PNG files
python viz_toolkit.py --chart all --save

# 5. List available charts
python viz_toolkit.py --list
```

## CLI Reference

| Argument | Choices | Default | Description |
|----------|---------|---------|-------------|
| `--chart` | `all`, `study`, `marks`, `sales`, `bill`, `covid` | `all` | Select which chart to generate |
| `--save` | — | `False` | Save charts to `output/` instead of displaying |
| `--list` | — | `False` | Show available chart names and exit |

Saved images are written to `output/` at **150 DPI** with tight bounding boxes.

## Requirements

- Python 3.6+
- matplotlib 3.6+

## Project Structure

```
viz-toolkit/
├── viz_toolkit.py     # Main application
├── requirements.txt   # Dependencies
├── images/            # Preview images for README
├── output/            # Generated charts (git-ignored)
├── .gitignore
└── README.md
```

## License

MIT
