import hashlib
import shutil
from pathlib import Path
from zipfile import ZipFile

DATA_ROOT = Path.home() / "IncidentLensData"
RAW_DIR = DATA_ROOT / "raw"
ZIP_PATH = RAW_DIR / "HDFS_v1.zip"

EXPECTED_HASH = "04f919f2185821f23f045dca611a7586429bdabc601bd7b43f30005f8e289b01"

FILES = {
    "HDFS.log": "HDFS.log",
    "preprocessed/anomaly_label.csv": "anomaly_label.csv",
}

CHUNK_SIZE = 1024 * 1024


def verify_archive():
    if not ZIP_PATH.is_file():
        raise FileNotFoundError(f"Archive missing: {ZIP_PATH}")

    with ZIP_PATH.open("rb") as file:
        checksum = hashlib.file_digest(file, "sha256").hexdigest()

    if checksum != EXPECTED_HASH:
        raise ValueError("Archive checksum mismatch")

    print("Archive integrity verified")


def extract_files():
    with ZipFile(ZIP_PATH, "r") as archive:
        for source, destination in FILES.items():
            output_path = RAW_DIR / destination
            temp_path = output_path.with_suffix(output_path.suffix + ".part")

            print(f"Extracting {source}...")

            with archive.open(source) as src, temp_path.open("wb") as dst:
                shutil.copyfileobj(src, dst, length=CHUNK_SIZE)

            expected_size = archive.getinfo(source).file_size

            if temp_path.stat().st_size != expected_size:
                raise ValueError(f"Size mismatch: {source}")

            temp_path.replace(output_path)

            print(f"Extracted {destination}")


def main():
    verify_archive()
    extract_files()
    print("Extraction completed successfully")


if __name__ == "__main__":
    main()
