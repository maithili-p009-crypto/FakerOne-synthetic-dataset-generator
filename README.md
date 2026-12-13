# Synthetic Dataset Generator and Quality Evaluator

A Python-based project that generates synthetic customer data, evaluates its quality, and compares its statistical distributions with a real-world reference dataset (PaySim).

## Overview

This project explores synthetic data generation and evaluation through data quality checks, statistical distribution matching, correlation analysis, and automated reporting.

It generates 1,000 synthetic customer records using Faker and evaluates how closely selected numerical features resemble a reference dataset.

## Key Features

- **Synthetic Data Generation:** Creates 1,000 customer records using Faker, NumPy, and Pandas.
- **Data Quality Validation:** Detects missing values, duplicate records, invalid ages, and negative financial values.
- **Statistical Analysis:** Generates numerical summaries, categorical summaries, and correlation matrices.
- **Distribution Matching:** Compares and improves selected numerical distributions using PaySim reference data.
- **Joint Distribution Matching:** Preserves relationships between selected numerical features by sampling paired reference records.
- **Quality Scoring:** Calculates completeness, uniqueness, validity, and distribution similarity scores.
- **Correlation Evaluation:** Compares Pearson correlation across original and matched datasets.
- **HTML Reporting:** Generates a visual data quality report with charts and evaluation results.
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
project-faker-one/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── reference/
│
├── src/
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
│   └── data_quality_report.html
│
├── tests/
│
├── notebooks/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd project-faker-one
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Dataset Setup

This project uses the PaySim dataset as its reference dataset.

Download the PaySim dataset and place the CSV file at:

```text
data/reference/paysim.csv
```

The project loads the first 10,000 records for evaluation.

**Note:** The reference dataset is not included in this repository because of its large file size.

## Running the Project

Run the modules from the project root directory.

### 1. Generate synthetic data

```bash
python -m src.data_generator
```

### 2. Load reference data

```bash
python -m src.reference_loader
```

### 3. Perform distribution matching

```bash
python -m src.distribution_matcher
```

### 4. Perform joint distribution matching

```bash
python -m src.joint_distribution_matcher
```

### 5. Evaluate distributions

```bash
python -m src.distribution_evaluator
```

### 6. Evaluate correlations

```bash
python -m src.correlation_evaluator
```

### 7. Generate the HTML report

```bash
python -m src.report_generator
```

## Evaluation Results

The following results were obtained during project evaluation.

### Quality Score Comparison

| Dataset | Overall Quality Score |
|---|---:|
| Original Synthetic Data | 90.43 |
| Distribution Matched Data | 98.22 |

### Distribution Evaluation

| Reference Feature | Original KS Statistic | Matched KS Statistic |
|---|---:|---:|
| Transaction Amount | 0.3410 | 0.0400 |
| Account Balance | 0.4247 | 0.1025 |

Lower KS statistics indicate closer empirical distributions.

### Correlation Evaluation

| Dataset | Pearson Correlation |
|---|---:|
| PaySim Reference | 0.1232 |
| Original Synthetic | 0.0183 |
| Independent Matching | -0.0224 |
| Joint Matching | 0.0950 |

Joint matching produced a correlation closer to the reference for the selected feature pair.

## Generated Outputs

The project generates:

- Synthetic customer datasets
- Distribution evaluation results
- Correlation comparison results
- Quality scorecards
- Statistical summaries
- Data visualization graphs
- HTML data quality report

Main report:

```text
reports/data_quality_report.html
```

Open this file in a browser to view the evaluation report.

## Testing

Run the automated test suite using:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

**Latest test result:** 10 tests passed.

## Limitations

- Distribution matching currently uses reference-data resampling.
- Joint matching resamples paired reference records.
- These matching approaches do not provide differential privacy.
- Evaluation focuses on selected numerical features and one correlation pair.
- The quality score uses a project-defined formula and is not an industry-standard metric.

## Future Improvements

- Implement privacy-preserving synthetic data generation.
- Improve multivariate distribution modelling.
- Evaluate categorical and mixed-type relationships.
- Expand statistical and privacy evaluation.
- Develop an interactive dashboard using Streamlit.

## Author

**Maithili Patil**  
Third-Year Computer Engineering Student  
Pune, Maharashtra, India

---

*Built as a hands-on project to explore synthetic data generation, statistical evaluation, and data quality assessment.*