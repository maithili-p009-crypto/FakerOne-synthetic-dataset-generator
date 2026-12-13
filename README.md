# FakerOne — Synthetic Dataset Generator and Quality Evaluator

A Python-based project for generating synthetic customer data, evaluating data quality, and comparing statistical distributions with a real-world reference dataset (PaySim).

## Overview

FakerOne explores synthetic data generation and evaluation through data validation, statistical analysis, distribution matching, correlation analysis, and automated reporting.

The project generates **1,000 synthetic customer records** using Faker and evaluates selected numerical features against a sample of the PaySim dataset.

## Features

- **Synthetic Data Generation:** Generates customer records using Faker, NumPy, and Pandas.
- **Data Quality Validation:** Identifies missing values, duplicate records, invalid ages, and negative financial values.
- **Statistical Analysis:** Produces numerical summaries, categorical summaries, and correlation matrices.
- **Distribution Matching:** Uses reference-data sampling to improve the similarity of selected numerical distributions.
- **Joint Distribution Matching:** Samples paired reference records to better preserve relationships between selected numerical features.
- **Quality Scoring:** Evaluates completeness, uniqueness, validity, and distribution similarity.
- **Correlation Evaluation:** Compares Pearson correlation across reference, original synthetic, and matched datasets.
- **Visual Reporting:** Generates statistical graphs and an HTML data quality report.
- **Automated Testing:** Includes unit tests for core project functionality.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Faker | Synthetic data generation |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SciPy | Statistical evaluation |
| Scikit-learn | Machine learning ecosystem |

## Project Structure

```text
FakerOne-synthetic-dataset-generator/
│
├── data/                         # Created locally at runtime
│   ├── raw/
│   ├── processed/
│   └── reference/
│
├── src/
│   ├── __init__.py
│   ├── data_generator.py
│   ├── data_cleaner.py
│   ├── data_analyzer.py
│   ├── visualizer.py
│   ├── quality_checker.py
│   ├── reference_loader.py
│   ├── stastical_evaluator.py
│   ├── distribution_matcher.py
│   ├── distribution_evaluator.py
│   ├── quality_scorer.py
│   ├── joint_distribution_matcher.py
│   ├── correlation_evaluator.py
│   └── report_generator.py
│
├── reports/
│   ├── graphs/
│   ├── quality_scorecard.csv
│   ├── distribution_evaluation.csv
│   ├── correlation_comparison.csv
│   └── data_quality_report.html
│
├── tests/
│   ├── test_correlation_evaluator.py
│   ├── test_distribution_evaluator.py
│   ├── test_matching.py
│   ├── test_quality_checker.py
│   ├── test_quality_scorer.py
│   └── test_report_generator.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/maithili-p009-crypto/FakerOne-synthetic-dataset-generator.git
cd FakerOne-synthetic-dataset-generator
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Dataset Setup

The project uses the PaySim dataset as its reference dataset.

Place the downloaded PaySim CSV file at:

```text
data/reference/paysim.csv
```

Create the required directories if they do not already exist:

```bash
mkdir -p data/raw data/processed data/reference
```

The reference loader reads the first 10,000 records for evaluation.

**Note:** The PaySim reference dataset and generated CSV datasets are excluded from this repository. You must provide the reference dataset locally before running the evaluation workflow.

## Running the Project

Run commands from the repository's root directory.

### 1. Generate synthetic customer data

```bash
python -m src.data_generator
```

Generates the synthetic customer dataset in `data/raw/`.

### 2. Load the reference dataset

```bash
python -m src.reference_loader
```

Loads and displays information about the PaySim reference data.

### 3. Perform independent distribution matching

```bash
python -m src.distribution_matcher
```

Creates a distribution-matched dataset using independently sampled reference values.

### 4. Perform joint distribution matching

```bash
python -m src.joint_distribution_matcher
```

Creates a dataset using paired reference records to preserve the relationship between selected numerical features.

### 5. Evaluate distributions

```bash
python -m src.distribution_evaluator
```

Compares the original and matched numerical distributions using the Kolmogorov–Smirnov (KS) test.

### 6. Evaluate correlations

```bash
python -m src.correlation_evaluator
```

Compares Pearson correlations across the reference and synthetic datasets.

### 7. Generate the HTML report

```bash
python -m src.report_generator
```

Generates the data quality report and correlation visualizations.

## Evaluation Results

The following results were obtained during project evaluation.

### 1. Quality Score Comparison

| Dataset | Overall Quality Score |
|---|---:|
| Original Synthetic Data | 90.43 |
| Distribution Matched Data | 98.22 |

The scores are calculated using a project-defined quality scoring formula.

### 2. Distribution Evaluation

The Kolmogorov–Smirnov statistic measures the difference between two empirical distributions. Lower values indicate closer distribution similarity.

| Feature | Original KS Statistic | Matched KS Statistic |
|---|---:|---:|
| Transaction Amount | 0.3410 | 0.0400 |
| Account Balance | 0.4247 | 0.1025 |

### 3. Correlation Evaluation

| Dataset | Pearson Correlation |
|---|---:|
| PaySim Reference | 0.1232 |
| Original Synthetic | 0.0183 |
| Independent Matching | -0.0224 |
| Joint Matching | 0.0950 |

Joint matching produced a correlation closer to the reference for the selected feature pair.

## Visualizations

### Age Distribution

![Age Distribution](reports/graphs/age_distribution.png)

### Transaction Distribution

![Transaction Distribution](reports/graphs/transaction_distribution.png)

### Joint Matching Correlation

![Joint Matching Correlation](reports/graphs/joint_matching_correlation.png)

## Generated Reports

The project generates:

- Synthetic customer datasets
- Data quality validation results
- Numerical and categorical statistical summaries
- Distribution evaluation results
- Correlation comparison results
- Quality scorecards
- Data visualization graphs
- HTML data quality report

The main report is available at:

`reports/data_quality_report.html`

Open the HTML file in a browser to view the complete report.

## Testing

Run the automated test suite:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

**Latest verified result: 10 tests passed.**

## Limitations

- Distribution matching currently relies on resampling values from the reference dataset.
- Joint matching resamples paired reference records.
- These approaches do not provide differential privacy.
- Evaluation focuses on selected numerical features and one correlation pair.
- The quality score is project-defined and is not an industry-standard benchmark.
- Improved marginal distribution similarity does not necessarily imply that all statistical relationships are preserved.

## Future Improvements

- Implement privacy-preserving synthetic data generation.
- Explore advanced multivariate distribution modelling.
- Evaluate categorical and mixed-type feature relationships.
- Expand statistical fidelity and privacy evaluation.
- Develop an interactive dashboard using Streamlit.

## Author

**Maithili Patil**  
Computer Engineering Student  
Pune, Maharashtra, India

---

*FakerOne — Exploring synthetic data generation, statistical fidelity, and data quality evaluation.*