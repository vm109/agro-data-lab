from pathlib import Path
import pandas as pd


def load_csv(file_path: str | Path) -> pd.DataFrame:
    """Load a CSV dataset into a Pandas DataFrame."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    if file_path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported currently.")

    return pd.read_csv(file_path)


def discover_csv_files(directory: str | Path) -> list[Path]:
    """Discover CSV files recursively in a directory."""

    directory = Path(directory)

    if not directory.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")

    return sorted(directory.rglob("*.csv"))