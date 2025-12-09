# Pharma Signal Dashboard 🩺

Interactive Streamlit dashboard built on real FDA FAERS drug adverse event data (openFDA `/drug/event` bulk JSON).

Features:
- Loads and flattens nested adverse event JSON into a clean Pandas DataFrame
- Filters by serious vs non-serious events, reaction outcome, date range, and reaction term
- Visualizes:
  - Top MedDRA reaction terms
  - Serious vs non-serious counts
  - Monthly trend of reactions
- Supports exporting filtered results as CSV for further analysis

Tech stack:
- Python, Pandas, NumPy
- Streamlit
- openFDA / FAERS drug adverse event data
