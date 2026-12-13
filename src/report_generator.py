
import pandas as pd
import os
import seaborn as sns
import matplotlib.pyplot as plt
import io
import base64
from datetime import datetime

from src.quality_checker import check_data_quality
from src.quality_scorer import generate_scorecard
from src.reference_loader import load_reference_data


# --------------------------------------------------
# CHART 1 AND 2: QUALITY SCORE + KS COMPARISON
# --------------------------------------------------

def create_chart_images(scorecard, evaluation_df):

    metrics = [
        "Completeness",
        "Uniqueness",
        "Validity",
        "Distribution Similarity",
        "Overall Score"
    ]

    original = scorecard.iloc[0][metrics]
    matched = scorecard.iloc[1][metrics]

    x = range(len(metrics))
    width = 0.35

    # Quality score chart
    fig, ax = plt.subplots(figsize=(11, 5))

    ax.bar(
        [i - width / 2 for i in x],
        original,
        width,
        label="Original Synthetic Data"
    )

    ax.bar(
        [i + width / 2 for i in x],
        matched,
        width,
        label="Independent Distribution Matched Data"
    )

    ax.set_title("Data Quality Score Comparison")
    ax.set_ylabel("Score (%)")
    ax.set_ylim(0, 110)
    ax.set_xticks(list(x))
    ax.set_xticklabels(metrics, rotation=15, ha="right")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    buffer1 = io.BytesIO()
    fig.savefig(buffer1, format="png", dpi=120)
    buffer1.seek(0)

    quality_chart = base64.b64encode(
        buffer1.getvalue()
    ).decode("utf-8")

    plt.close(fig)

    # KS statistic chart
    fig, ax = plt.subplots(figsize=(9, 5))

    labels = evaluation_df["Reference_Column"].tolist()
    original_ks = evaluation_df["Original_KS"].tolist()
    matched_ks = evaluation_df["Matched_KS"].tolist()

    x = range(len(labels))

    ax.bar(
        [i - width / 2 for i in x],
        original_ks,
        width,
        label="Original Synthetic Data"
    )

    ax.bar(
        [i + width / 2 for i in x],
        matched_ks,
        width,
        label="Independent Distribution Matched Data"
    )

    ax.set_title("Distribution Similarity (KS Statistic)")
    ax.set_ylabel("KS Statistic (Lower is Better)")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    buffer2 = io.BytesIO()
    fig.savefig(buffer2, format="png", dpi=120)
    buffer2.seek(0)

    distribution_chart = base64.b64encode(
        buffer2.getvalue()
    ).decode("utf-8")

    plt.close(fig)

    return quality_chart, distribution_chart


# --------------------------------------------------
# CORRELATION HEATMAPS
# --------------------------------------------------

def generate_correlation_heatmaps(
    reference_df,
    original_df,
    matched_df,
    joint_df
):

    os.makedirs("reports/graphs", exist_ok=True)

    reference_features = reference_df[
        ["amount", "oldbalanceOrg"]
    ].rename(columns={
        "amount": "Transaction Amount",
        "oldbalanceOrg": "Account Balance"
    })

    original_features = original_df[
        ["transaction_amount", "account_balance"]
    ].rename(columns={
        "transaction_amount": "Transaction Amount",
        "account_balance": "Account Balance"
    })

    matched_features = matched_df[
        ["transaction_amount", "account_balance"]
    ].rename(columns={
        "transaction_amount": "Transaction Amount",
        "account_balance": "Account Balance"
    })

    joint_features = joint_df[
        ["transaction_amount", "account_balance"]
    ].rename(columns={
        "transaction_amount": "Transaction Amount",
        "account_balance": "Account Balance"
    })

    datasets = {
        "PaySim Reference": reference_features,
        "Original Synthetic Data": original_features,
        "Independent Matching": matched_features,
        "Joint Matching": joint_features
    }

    for name, df in datasets.items():

        correlation_matrix = df.corr(method="pearson")

        plt.figure(figsize=(7, 5))

        sns.heatmap(
            correlation_matrix,
            annot=True,
            cmap="coolwarm",
            vmin=-1,
            vmax=1,
            center=0,
            square=True,
            linewidths=1,
            fmt=".2f"
        )

        plt.title(
            f"Correlation Heatmap - {name}",
            fontsize=13,
            fontweight="bold"
        )

        plt.tight_layout()

        filename = name.lower().replace(" ", "_")
        filepath = f"reports/graphs/{filename}_correlation.png"

        plt.savefig(
            filepath,
            dpi=150,
            bbox_inches="tight"
        )

        plt.close()

        print(f"Heatmap saved: {filepath}")

    print("\nAll correlation heatmaps generated successfully!")


# --------------------------------------------------
# FOUR-DATASET CORRELATION COMPARISON CHART
# --------------------------------------------------

def create_correlation_comparison_chart(correlation_df):

    fig, ax = plt.subplots(figsize=(10, 5))

    datasets = correlation_df["Dataset"]
    correlations = correlation_df["Pearson Correlation"]

    reference_value = correlations.iloc[0]

    bars = ax.bar(
        datasets,
        correlations
    )

    ax.axhline(
        y=reference_value,
        linestyle="--",
        label=f"Reference Correlation ({reference_value:.4f})"
    )

    ax.set_title("Correlation Comparison Across Four Datasets")
    ax.set_ylabel("Pearson Correlation")
    ax.set_ylim(-1, 1)
    ax.tick_params(axis="x", rotation=15)
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    for bar, value in zip(bars, correlations):

        offset = 0.04 if value >= 0 else -0.07

        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + offset,
            f"{value:.4f}",
            ha="center"
        )

    plt.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=120)
    buffer.seek(0)

    chart = base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")

    plt.close(fig)

    return chart


# --------------------------------------------------
# MAIN HTML REPORT GENERATOR
# --------------------------------------------------

def generate_data_quality_report():

    os.makedirs("reports", exist_ok=True)

    # Load datasets
    original_df = pd.read_csv(
        "data/raw/customer_data.csv"
    )

    matched_df = pd.read_csv(
        "data/processed/customer_data_matched.csv"
    )

    joint_df = pd.read_csv(
        "data/processed/customer_data_joint_matched.csv"
    )

    reference_df = load_reference_data()

    # Generate four correlation heatmaps
    generate_correlation_heatmaps(
        reference_df,
        original_df,
        matched_df,
        joint_df
    )

    # Run quality checks
    original_quality = check_data_quality(original_df)
    matched_quality = check_data_quality(matched_df)

    # Dataset overview
    overview = pd.DataFrame([
        {
            "Dataset": "Original Synthetic Data",
            "Rows": original_df.shape[0],
            "Columns": original_df.shape[1]
        },
        {
            "Dataset": "Independent Distribution Matched",
            "Rows": matched_df.shape[0],
            "Columns": matched_df.shape[1]
        },
        {
            "Dataset": "Joint Distribution Matched",
            "Rows": joint_df.shape[0],
            "Columns": joint_df.shape[1]
        }
    ])

    original_quality_df = pd.DataFrame(
        list(original_quality.items()),
        columns=["Quality Check", "Issues Found"]
    )

    matched_quality_df = pd.DataFrame(
        list(matched_quality.items()),
        columns=["Quality Check", "Issues Found"]
    )

    # Load distribution evaluation
    evaluation_path = "reports/distribution_evaluation.csv"

    if os.path.exists(evaluation_path):
        evaluation_df = pd.read_csv(evaluation_path)
    else:
        evaluation_df = pd.DataFrame({
            "Message": ["Run distribution_evaluator.py first."]
        })

    # Generate quality scorecard
    scorecard = generate_scorecard()

    quality_chart = ""
    distribution_chart = ""

    if {
        "Reference_Column", "Original_KS", "Matched_KS"
    }.issubset(evaluation_df.columns):

        quality_chart, distribution_chart = create_chart_images(
            scorecard,
            evaluation_df
        )

    # Load correlation comparison
    correlation_path = "reports/correlation_comparison.csv"

    if os.path.exists(correlation_path):

        correlation_df = pd.read_csv(correlation_path)

        correlation_chart = create_correlation_comparison_chart(
            correlation_df
        )

        correlation_chart_html = f"""
        <img
            src="data:image/png;base64,{correlation_chart}"
            style="width:100%; max-width:1000px;"
        >
        """

    else:

        correlation_df = pd.DataFrame({
            "Message": ["Run correlation_evaluator.py first."]
        })

        correlation_chart_html = (
            "<p>Correlation chart not available.</p>"
        )

    # Load statistical summaries
    numeric_path = "reports/numeric_summary.csv"
    categorical_path = "reports/categorical_summary.csv"

    if os.path.exists(numeric_path):
        numeric_df = pd.read_csv(numeric_path)
    else:
        numeric_df = pd.DataFrame({
            "Message": ["Numeric summary not available."]
        })

    if os.path.exists(categorical_path):
        categorical_df = pd.read_csv(categorical_path)
    else:
        categorical_df = pd.DataFrame({
            "Message": ["Categorical summary not available."]
        })

    # Generate HTML report
    report = f"""
    <html>
    <head>

        <title>Project Faker One - Quality Report</title>

        <style>

            body {{
                font-family: Arial, sans-serif;
                margin: 35px;
                background-color: #f5f7fa;
            }}

            h1, h2 {{
                color: #243b53;
            }}

            h3 {{
                color: #334e68;
            }}

            table {{
                border-collapse: collapse;
                width: 100%;
                margin-bottom: 25px;
                background: white;
            }}

            th, td {{
                border: 1px solid #ddd;
                padding: 10px;
                text-align: left;
            }}

            th {{
                background-color: #243b53;
                color: white;
            }}

            p {{
                color: #52606d;
                line-height: 1.6;
            }}

            img {{
                display: block;
                margin: 15px auto 30px;
            }}

            .scorecard {{
                background: white;
                padding: 20px;
                border-radius: 10px;
                margin-bottom: 25px;
            }}

            .note {{
                font-size: 13px;
                color: #64748b;
            }}

        </style>

    </head>

    <body>

        <h1>Project Faker One</h1>
        <h2>Automated Data Quality Report</h2>

        <p>
            Generated:
            {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}
        </p>

        <h2>1. Dataset Overview</h2>
        {overview.to_html(index=False)}

        <h2>2. Original Dataset Quality</h2>
        {original_quality_df.to_html(index=False)}

        <h2>3. Independent Matched Dataset Quality</h2>
        {matched_quality_df.to_html(index=False)}

        <h2>4. Numerical Statistical Summary</h2>
        {numeric_df.to_html(index=False)}

        <h2>5. Categorical Statistical Summary</h2>
        {categorical_df.to_html(index=False)}

        <h2>6. Overall Data Quality Scorecard</h2>

        <div class="scorecard">

            {scorecard.to_html(index=False)}

            <h3>Quality Metrics Visualization</h3>

            <img
                src="data:image/png;base64,{quality_chart}"
                style="width:100%; max-width:1000px;"
            >

        </div>

        <h2>7. Distribution Evaluation</h2>

        {evaluation_df.to_html(index=False)}

        <div class="scorecard">

            <h3>Distribution Comparison Visualization</h3>

            <img
                src="data:image/png;base64,{distribution_chart}"
                style="width:100%; max-width:900px;"
            >

        </div>

        <h2>8. Correlation Heatmap Analysis</h2>

        <p>
            Comparison of numerical feature relationships across
            the reference, original synthetic, independent matched
            and joint matched datasets.
        </p>

        <h3>8.1 PaySim Reference Dataset</h3>

        <img src="graphs/paysim_reference_correlation.png"
             style="width:100%; max-width:650px;">

        <h3>8.2 Original Synthetic Dataset</h3>

        <img src="graphs/original_synthetic_data_correlation.png"
             style="width:100%; max-width:650px;">

        <h3>8.3 Independent Distribution Matched Dataset</h3>

        <img src="graphs/independent_matching_correlation.png"
             style="width:100%; max-width:650px;">

        <h3>8.4 Joint Distribution Matched Dataset</h3>

        <img src="graphs/joint_matching_correlation.png"
             style="width:100%; max-width:650px;">

        <h2>9. Four-Dataset Correlation Comparison</h2>

        <p>
            Comparison of Pearson correlation between
            Transaction Amount and Account Balance.
        </p>

        {correlation_df.to_html(index=False)}

        <h3>Correlation Visualization</h3>

        {correlation_chart_html}

        <h3>Key Finding</h3>

        <p>
            Joint distribution matching achieved a Pearson
            correlation of 0.0950 compared with 0.1232 in
            the PaySim reference dataset. It preserved the
            relationship more closely than independent matching.
        </p>

        <p class="note">
            Joint matching uses paired resampling from reference
            data. This experiment does not establish privacy
            protection or independent synthetic-data generation.
        </p>

        <p>End of Report - Project Faker One</p>

    </body>
    </html>
    """

    report_path = "reports/data_quality_report.html"

    with open(report_path, "w", encoding="utf-8") as file:
        file.write(report)

    print("\nData quality report generated successfully!")
    print("Report saved at:", report_path)


if __name__ == "__main__":
    generate_data_quality_report()
