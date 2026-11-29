# Marathon Finish Time Prediction

Can I predict a runner's marathon finish time from their training data?

## Project Structure

```
marathon-capstone/
├── data/
│   ├── raw/              <- Original data from Kaggle
│   └── processed/        <- Cleaned data
├── notebooks/
│   └── 01_analysis.ipynb <- Main analysis notebook
├── src/
│   └── features.py       <- Data cleaning functions
├── requirements.txt
└── brief.txt
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Results

| | MAE |
|---|---|
| Baseline (guess average) | 18.7 minutes |
| Linear Regression model | 4.8 minutes |
| Improvement | 13.9 minutes |

## Data

Source: Kaggle "Marathon time Predictions"  
87 runners, Prague 2017 marathon  
Features used: `km4week`, `sp4week`, `Category`, `Wall21`, `wall21_double`  
Target: `MarathonTime`
