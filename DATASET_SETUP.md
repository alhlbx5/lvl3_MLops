# Dataset Setup Instructions

## Problem
The dataset `day.csv` and `hour.csv` are not currently found at:
- `/Users/alhlbx5/Downloads/bike+sharing+dataset/`

## Solution — Download the dataset

1. Download from the UCI Machine Learning Repository:
   - Link: https://archive.ics.uci.edu/ml/datasets/Bike+Sharing+Dataset
   - Or direct zip: https://archive.ics.uci.edu/ml/machine-learning-databases/00275/Bike-Sharing-Dataset.zip

2. Extract the zip file to your Downloads folder or project folder:
   ```bash
   # Option A: Extract to Downloads
   cd ~/Downloads
   unzip Bike-Sharing-Dataset.zip -d bike+sharing+dataset
   
   # Option B: Extract to project folder (recommended for this class)
   cd /Users/alhlbx5/Documents/lvl3_MLops
   unzip ~/Downloads/Bike-Sharing-Dataset.zip -d bike+sharing+dataset
   ```

3. After extracting, update the notebook path:
   - If you extracted to Downloads, use:
     ```python
     path = "/Users/alhlbx5/Downloads/bike+sharing+dataset/day.csv"
     ```
   - If you extracted to the project folder, use:
     ```python
     path = "/Users/alhlbx5/Documents/lvl3_MLops/bike+sharing+dataset/day.csv"
     ```

## Quick verification (run in terminal)
```bash
# Check if file exists (Downloads)
ls -lh ~/Downloads/bike+sharing+dataset/day.csv

# Check if file exists (project folder)
ls -lh /Users/alhlbx5/Documents/lvl3_MLops/bike+sharing+dataset/day.csv
```

## Next steps after dataset is present
1. Update the path in your notebook cell 1.
2. Run the cell — you should see:
   - `exists: True`
   - `shape: (731, 16)` (or similar)
   - Column names printed
   - First 5 rows displayed
3. Continue to the next EDA steps (missing values, integrity check, plots).
