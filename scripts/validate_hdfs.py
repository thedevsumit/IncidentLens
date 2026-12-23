import hashlib
import json
from pathlib import Path

import pandas as pd
from extract_hdfs import RAW_DIR, ZIP_PATH, verify_archive

LOG_PATH = RAW_DIR / "HDFS.log"
LABEL_PATH = RAW_DIR / "anomaly_label.csv"

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_PATH = REPORT_DIR / "dataset_metadata.json"


def count_log_lines():
    with LOG_PATH.open("rb") as file:
        return sum(1 for _ in file)


def calculate_sha256(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def validate_labels():
    df = pd.read_csv(
        LABEL_PATH,
        dtype="string",
        skip_blank_lines=False,
    )

    if list(df.columns) != ["BlockId", "Label"]:
        raise ValueError("Unexpected label file schema")

    missing_ids = int(df["BlockId"].isna().sum())
    missing_labels = int(df["Label"].isna().sum())

    duplicate_ids = int(df["BlockId"].dropna().duplicated().sum())

    conflicting_labels = int((df.groupby("BlockId")["Label"].nunique() > 1).sum())

    invalid_ids = int((~df["BlockId"].dropna().str.fullmatch(r"blk_-?\d+")).sum())

    invalid_labels = int((~df["Label"].dropna().isin(["Normal", "Anomaly"])).sum())

    normal = int((df["Label"] == "Normal").sum())
    anomaly = int((df["Label"] == "Anomaly").sum())

    total = len(df)

    if total == 0:
        raise ValueError("Empty label dataset")

    return {
        "total_label_rows": total,
        "unique_block_ids": int(df["BlockId"].nunique()),
        "missing_block_ids": missing_ids,
        "missing_labels": missing_labels,
        "duplicate_block_ids": duplicate_ids,
        "conflicting_labels": conflicting_labels,
        "invalid_block_ids": invalid_ids,
        "invalid_labels": invalid_labels,
        "normal_count": normal,
        "anomaly_count": anomaly,
        "normal_percentage": round(normal / total * 100, 4),
        "anomaly_percentage": round(anomaly / total * 100, 4),
        "imbalance_ratio": round(normal / anomaly, 4) if anomaly else None,
    }


def main():
    print("Verifying archive...")
    verify_archive()

    print("Counting raw log entries...")
    log_count = count_log_lines()

    print("Validating anomaly labels...")
    label_stats = validate_labels()

    print("Calculating checksums...")

    metadata = {
        "dataset": "Loghub HDFS",
        "version": "v1",
        "source": "https://zenodo.org/records/8196385",
        "raw_logs": {
            "total_lines": log_count,
            "size_bytes": LOG_PATH.stat().st_size,
        },
        "labels": label_stats,
        "sha256": {
            "archive": calculate_sha256(ZIP_PATH),
            "logs": calculate_sha256(LOG_PATH),
            "labels": calculate_sha256(LABEL_PATH),
        },
    }

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    with REPORT_PATH.open("w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=4)

    print(json.dumps(metadata, indent=4))

    print(f"Metadata saved to {REPORT_PATH}")

    quality_checks = [
        "missing_block_ids",
        "missing_labels",
        "duplicate_block_ids",
        "conflicting_labels",
        "invalid_block_ids",
        "invalid_labels",
    ]

    if any(label_stats[key] > 0 for key in quality_checks):
        raise ValueError("Label quality checks failed. Review metadata.")

    if log_count != 11_175_629:
        raise ValueError("Unexpected raw log count")

    if not label_stats["normal_count"] or not label_stats["anomaly_count"]:
        raise ValueError("Both label classes must be present")

    print("Dataset validation passed")


if __name__ == "__main__":
    main()
