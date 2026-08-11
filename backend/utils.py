import os
import pandas as pd


def ensure_directories():
    """Create required project directories."""

    directories = [
        "data/uploads",
        "data/processed",
        "reports",
    ]

    for directory in directories:
        os.makedirs(directory, exist_ok=True)


def load_dataset(file_path):
    """Load CSV or Excel dataset."""

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".csv":
        return pd.read_csv(file_path)

    if extension in [".xlsx", ".xls"]:
        return pd.read_excel(file_path)

    raise ValueError(
        "Unsupported file format. Please upload CSV or Excel."
    )


def save_uploaded_file(uploaded_file):
    """Save Streamlit uploaded file."""

    ensure_directories()

    file_path = os.path.join(
        "data/uploads",
        uploaded_file.name
    )

    with open(file_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    return file_path