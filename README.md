# ParkHive Customer Discovery — Data Analysis

A data-analysis project that processes raw parking-survey responses and reproduces the kind of
insight charts used in ParkHive's "Customer Discovery" pitch deck slide: respondent split by
city, WhatsApp-adoption willingness, and frustration frequency.

## Data
`data/survey_responses.csv` is a representative sample (12 rows) reconstructed from the deck's
published survey-results table (timestamps, city, frequency, search time, frustrations,
willingness metrics). It's included so the analysis is fully reproducible; swap in the full
50+ response dataset to reproduce the deck's exact percentages (e.g., 83% unplanned trips).

## What it does
- Loads and cleans survey CSV data with pandas
- Computes summary statistics (city split, role split, willingness to pay, % reporting long
  search times)
- Generates three charts to `output/`:
  - `respondent_split.png` — donut chart of city distribution
  - `whatsapp_willingness.png` — donut chart of Yes/Maybe/No WhatsApp adoption
  - `frustration_frequency.png` — horizontal bar chart of most-cited frustrations

## Run it
```bash
pip install -r requirements.txt
python analyze.py
```

## Tech stack
Python, pandas, matplotlib.

## Possible extensions
- Connect directly to a live Google Forms/Sheets export instead of a static CSV
- Add statistical significance testing when comparing driver vs. operator responses
- Turn this into a Streamlit app for non-technical stakeholders to explore interactively
