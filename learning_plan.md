# Bike Sharing: Step-by-step Learning Plan

Purpose
-------
This document is a detailed, interactive plan you can follow to learn how to explore, clean, preprocess, and model the Bike Sharing dataset (hourly). We'll work one small step at a time. After each step you run locally, paste the result here and I'll interpret it and tell you the next step.

Interactive protocol (how we'll work)
------------------------------------
- I'll give you a single tiny action to run (example: count rows).
- You run it in your environment (Jupyter, Python REPL, or terminal) and paste the short output here.
- I interpret the output, explain what it means, and give the next tiny action.
- We'll iterate until we've completed EDA, preprocessing design, modeling, tuning, and tracking.

Which dataset to use
--------------------
- Recommended start: `hour.csv` (hourly predictions required by your class).
- Alternative: `day.csv` (daily aggregated) — easier but not the required objective.

Environments / tools you can use to run the steps
-------------------------------------------------
You have three simple options. Pick whichever you prefer.

1) Jupyter Notebook (recommended for learning)
   - Pros: interactive cells, plots inline, easy to iterate.
   - How to open: `jupyter notebook` or `jupyter lab` in the dataset folder; create a new Python 3 notebook.
   - I will give you exact single-cell code to paste and run for each step.

2) Python REPL / IPython
   - Pros: fast for quick checks.
   - How to open: run `python` or `ipython` in terminal. Use `import pandas as pd` and then run commands.

3) Terminal/shell commands (quick file checks)
   - Pros: fastest for file-level checks (like counting rows).
   - Examples: `wc -l` to count lines, `head -n 5` to show first 5 lines.

If you're unsure, use Jupyter. If you prefer typing single commands, use terminal. Tell me which environment you will use.

Safety note: We'll only read and analyze files locally; nothing is uploaded anywhere.

Beginner checklist — first small steps
-------------------------------------
We'll follow these micro-steps in order. After each one you paste the output here and I'll guide the next.

Step 0 — Confirm dataset path
- Tell me the exact path you'll use. Example: `/Users/alhlbx5/Downloads/bike+sharing+dataset/hour.csv`.

Step 1 — Count rows & columns (very small)
- Purpose: confirm file loads and see how big it is.
- What to run (pick one of the three options):
  - Terminal (fast):
    - Count lines including header: `wc -l /path/to/hour.csv`
    - Show column headers: `head -n 1 /path/to/hour.csv`
  - Python (pandas) in Jupyter or REPL:
    - `import pandas as pd`
    - `df = pd.read_csv('/path/to/hour.csv')`
    - `df.shape`  # returns (rows, cols)
    - `list(df.columns)`

- Expected output examples:
  - `wc -l` -> `17381 /.../hour.csv` (first number is line count including header)
  - `df.shape` -> `(17380, 17)` meaning 17,380 data rows and 17 columns (example)
- What to paste here: The exact `wc -l` output or the `df.shape` tuple and columns list.

When you paste the result, I will respond with:
- Interpretation (rows vs header, how many data rows),
- Any immediate action (e.g., "now show first 5 rows").

Step 2 — Show first 5 rows (head)
- Purpose: inspect values and types at a glance.
- Terminal: `head -n 6 /path/to/hour.csv` (6 lines: header + 5 rows)
- Python: `df.head()`
- Paste the 5 rows or screenshot text; I'll explain what to look for.

Step 3 — Data types and missing values
- Purpose: check types and missingness.
- Python (recommended): `df.info()` and `df.isna().sum()`
- Paste the `info()` output and the missing-value counts.

Step 4 — Integrity check: cnt == casual + registered
- Purpose: ensure target equals sum of components.
- Python: `((df['cnt'] != df['casual'] + df['registered']).sum())`
- Expected: `0` mismatches. If not zero, we'll inspect mismatches.

Step 5 — Convert dates to datetime (conceptual; you'll run this later)
- Purpose: create a proper datetime index (combine `dteday` + `hr`) for time-based analysis and resampling.
- We'll do this step once Steps 1–4 confirm file integrity.

Detailed commands you can copy (Jupyter/Python)
-----------------------------------------------
If you're using a notebook, paste this into one cell to run Steps 1–4 (one cell at a time):

```python
import pandas as pd
path = '/path/to/hour.csv'  # <-- update
df = pd.read_csv(path)
print('shape:', df.shape)
print('columns:', df.columns.tolist())
print('\n-- head --')
print(df.head().to_string())
print('\n-- info --')
print(df.info())
print('\n-- missing values --')
print(df.isna().sum())
print('\n-- cnt integrity mismatches --')
print(((df['cnt'] != (df['casual'] + df['registered'])).sum()))
```

(If you prefer terminal commands, use `wc -l`, `head -n 6`, and `awk -F"," '{...}'` — but pandas is clearer for the later steps.)

Your next action (right now)
---------------------------
1. Tell me which environment you'll use: `jupyter`, `python` (REPL), or `terminal`.
2. Confirm dataset path (paste the path you will use).
3. Run Step 1 (count rows & columns) using the suggested command for your environment and paste the result here.

I'll wait for your output and then we'll continue with Step 2.

Notes on "uv" (dependency manager)
----------------------------------
You earlier mentioned `uv`. I don't recognize a mainstream Python dependency manager named `uv`. Common options:
- `venv` + `pip` (built-in, simplest)
- `pipenv` (virtualenv + Pipfile)
- `poetry` (modern, recommended for reproducible projects)
- `conda` (if you prefer conda envs)

We'll clarify and pick one when we set up the environment. For now you don't need to install anything to run Steps 1–4 (pandas is required to run the Python checks; if you don't have pandas we'll give a one-line install command).

End of file
