import os
import pandas as pd
import kagglehub
from typing import Optional

def initialize_data_dirs() -> None:
    """
    Creates the necessary directory structure for data storage.
    
    Business Logic:
        Ensures a clean separation between raw competitor data 
        and processed insights for auditability.
    """
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)

def fetch_sample_dataset(dataset_handle: str = "bitter/amazon-reviews") -> str:
    """
    Downloads a dataset from Kaggle using kagglehub.

    Args:
        dataset_handle (str): The Kaggle dataset identifier.

    Returns:
        str: The path to the downloaded raw data folder.
    """
    print(f"📥 Downloading dataset: {dataset_handle}...")
    path = kagglehub.dataset_download(dataset_handle)
    print(f"✅ Dataset downloaded to: {path}")
    return path

def load_review_data(file_path: str) -> pd.DataFrame:
    """
    Loads raw CSV data into a Pandas DataFrame.

    Business Logic:
        Standardizes data ingestion before the NLP pipeline begins.

    Args:
        file_path (str): Path to the .csv file.

    Returns:
        pd.DataFrame: Loaded review data.
    """
    try:
        df = pd.read_csv(file_path)
        print(f"📊 Successfully loaded {len(df)} reviews.")
        return df
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return pd.DataFrame()

if __name__ == "__main__":
    initialize_data_dirs()
    # Note: For actual usage, call fetch_sample_dataset() or 
    # point load_review_data() to a specific CSV file.