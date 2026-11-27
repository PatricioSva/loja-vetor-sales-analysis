
# Loja Vetor | Sales Data Analysis with Python

Exploratory data analysis and sales data automation for a fictional technology retail store.

This project complements my studies in Mathematics and Machine Learning and was inspired by the skills developed during the Amazing Data & AI Lab program (Nerd Data Lab).

> **Transparency:** All data is synthetic and generated for educational purposes. This project does not represent actual business transactions. AI assistance was used during development.

## Project Objectives

- Clean and preprocess sales data.
- Calculate revenue and gross profit.
- Analyze sales performance by channel.
- Rank products by sales volume and profitability.
- Evaluate simulated revenue targets.
- Prepare daily sales data for future Machine Learning experiments.

## Technologies

- Python
- Pandas
- Matplotlib
- Excel
- CSV
- Unit Testing

## Synthetic Results — September 2026

| Metric | Result |
|---|---:|
| Raw records | 214 |
| Removed records | 4 |
| Valid orders | 210 |
| Units sold | 352 |
| Total revenue | BRL 50,474.80 |
| Gross profit | BRL 24,150.80 |
| Top sales channel | Physical store |
| Top-selling product | USB Microphone |
| Revenue targets achieved | Peripherals and Audio |

Gross profit is calculated as sales revenue minus product acquisition costs. It does not represent net profit.

## Repository Structure

```text
loja-vetor-sales-analysis/
├── data/           # Input datasets
├── output/           # Processed data and charts
├── deliverables/         # Excel deliverable
├── tests/           # Automated tests
├── generate_data.py   # Synthetic data generation
├── analysis.py       # Data analysis pipeline
├── REPORT.md     # Technical report
├── DEVELOPMENT_LOG.md     # Development log
├── requirements.txt
└── README.md
```

## Getting Started

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
python -m unittest discover -s tests -v
```

To regenerate the synthetic input datasets:

```bash
python generate_data.py
python analysis.py
```

The Excel deliverable is provided separately. The analysis script regenerates CSV outputs and charts, but does not automatically regenerate the Excel workbook.

## Connection to Machine Learning

This project focuses on data preparation and exploratory analysis rather than predictive modeling.

The daily sales dataset provides a foundation for future experiments involving demand forecasting, chronological train-test splits, feature engineering, and data leakage prevention.

## Limitations

- All datasets and revenue targets are synthetic.
- Each order contains a single product type.
- Gross profit excludes taxes and operational expenses.
- Floating-point arithmetic is used for monetary calculations.
- No predictive model has been trained in this project.

## Author

**Alysson Henrique Patrício da Silva**

Computer Science Student | Academic Teaching Assistant

Machine Learning · Artificial Intelligence · Applied Mathematics

[GitHub](https://github.com/PatricioSva) |
[LinkedIn](https://www.linkedin.com/in/alysson-henrique-patrício-da-silva-596657449/)
