"""Create LaTeX rows and the English figure from the saved experiment outputs."""

import csv
import sys
from decimal import Decimal
from itertools import product
from pathlib import Path

REPORT = Path(__file__).resolve().parent
ROOT = REPORT.parent
DATASETS = {"handbook": "Handbook", "sparkov": "Sparkov"}
MODELS = {
    "hist_gradient_boosting": "HistGradientBoosting",
    "isolation_forest": "Isolation Forest",
    "logistic_regression": "Logistic Regression",
}
BASELINE = "amount_baseline"
NAMES = {**MODELS, BASELINE: "Amount baseline"}
MODEL_KEYS = set(product(DATASETS, MODELS, ("A", "A+B")))
RESULT_KEYS = MODEL_KEYS | {(dataset, BASELINE, "") for dataset in DATASETS}
BUDGETS = (10, 25, 50, 100)


def read_csv(filename):
    with (ROOT / "data" / filename).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def key(row):
    return row["dataset"], row["algorithm"], row["feature_set"]


def checked_rows(filename, expected):
    rows = read_csv(filename)
    if len(rows) != len(expected) or {key(row) for row in rows} != expected:
        raise ValueError(f"Unexpected configuration coverage in {filename}")
    return rows


def write_rows(path, rows):
    text = "\n".join(" & ".join(str(cell) for cell in row) + r" \\" for row in rows)
    path.write_text(text + "\n", encoding="utf-8")


def display_key(row):
    return DATASETS[row["dataset"]], NAMES[row["algorithm"]], row["feature_set"] or "--"


def history_rows(results):
    for model, name in MODELS.items():
        changes = []
        for dataset in DATASETS:
            base = int(results[dataset, model, "A"]["fraud_found_at_50"])
            expanded = int(results[dataset, model, "A+B"]["fraud_found_at_50"])
            changes.append(f"{Decimal(expanded - base) / 63:+.2f}")
        yield name, *changes


def chart(output, results):
    # Reuse the plot used in stage 5, with English labels for this report.
    sys.path.insert(0, str(ROOT / "scripts"))
    from evaluate_test_stage5 import plot_weekly

    rows = read_csv("test_weekly_stage5.csv")
    expected = {(config, week) for config in RESULT_KEYS for week in range(1, 10)}
    actual = {(key(row), int(row["week"])) for row in rows}
    if len(rows) != len(expected) or actual != expected:
        raise ValueError("Expected nine weekly records for each test configuration")
    for row in rows:
        row["week"] = int(row["week"])
        row["fraud_found_at_50"] = int(row["fraud_found_at_50"])
        row["fraud_found_per_day_at_50"] = float(row["fraud_found_per_day_at_50"])
    for result in results:
        total = sum(row["fraud_found_at_50"] for row in rows if key(row) == key(result))
        if total != int(result["fraud_found_at_50"]):
            raise ValueError(f"Weekly test totals do not match for {key(result)}")
    plot_weekly(output, sorted(rows, key=lambda row: (key(row), row["week"])), english=True)


def main():
    results = checked_rows("test_results_stage5.csv", RESULT_KEYS)
    configs = checked_rows("selected_configurations_stage3.csv", MODEL_KEYS)
    recorded = {key(row): row for row in results}
    for row in configs:
        result = recorded[key(row)]
        if (row["config"], row["seed"]) != (result["config"], result["seed"]):
            raise ValueError(f"Test result does not match the selected configuration for {key(row)}")
    if any(row["test_days"] != "63" for row in results):
        raise ValueError("Expected 63 days for each test result")

    out = REPORT / "build"
    out.mkdir(exist_ok=True)
    write_rows(
        out / "top50.tex",
        (
            (*display_key(row), f"{int(row['fraud_found_at_50']):,}",
             f"{Decimal(row['fraud_found_per_day_at_50']):.2f}",
             rf"{100 * Decimal(row['precision_at_50']):.2f}\%",
             rf"{100 * Decimal(row['recall_at_50']):.2f}\%")
            for row in results
        ),
    )
    write_rows(
        out / "budgets.tex",
        (
            (*display_key(row), *(f"{int(row[f'fraud_found_at_{k}']):,}" for k in BUDGETS),
             f"{int(row['extra_fraud_at_51_to_100']):,}")
            for row in results
        ),
    )
    write_rows(out / "history.tex", history_rows(recorded))
    write_rows(
        out / "configurations.tex",
        (
            (*display_key(row), row["parameter_name"].replace("_", r"\_"),
             row["parameter_value"], row["seed"])
            for row in configs
        ),
    )
    chart(out / "weekly.pdf", results)


if __name__ == "__main__":
    main()
