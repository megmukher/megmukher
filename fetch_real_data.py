import os
import glob
import pandas as pd
from data_loader import initialize_data_dirs, fetch_sample_dataset

def prepare_actual_data(dataset_handle: str = "bitter/amazon-reviews") -> None:
    """
    Downloads real-world data from Kaggle and standardizes it for the pipeline.

    Business Logic:
        Transitions from 'Proof of Concept' (dummy data) to 'Market Analysis' 
        by ingesting thousands of actual customer touchpoints.
        If a file already exists at data/raw/reviews.csv, it aligns the schema.
    """
    # 1. Ensure directories exist
    initialize_data_dirs()
    target_path = "data/raw/reviews.csv"
    
    # 2. Check if the file already exists (Manual Fallback)
    if os.path.exists(target_path):
        print(f"📂 Found existing file at {target_path}. Aligning schema...")
        raw_df = pd.read_csv(target_path)
    else:
        # Try downloading if not found locally
        try:
            download_path = fetch_sample_dataset(dataset_handle)
            csv_files = glob.glob(os.path.join(download_path, "**", "*.csv"), recursive=True)
            if not csv_files:
                print("❌ No CSV files found in the downloaded dataset.")
                return
            raw_df = pd.read_csv(csv_files[0])
        except Exception as e:
            print(f"❌ Kaggle download failed and no local file found: {e}")
            print("\n💡 Troubleshooting Steps:")
            print(f"1. Check your internet connection.")
            print(f"2. MANUAL FALLBACK: Download the dataset and place it at {target_path}.")
            return

    print(f"📊 Raw dataset loaded. Shape: {raw_df.shape}")
    _standardize_and_save(raw_df, target_path)

def _standardize_and_save(raw_df: pd.DataFrame, output_path: str) -> None:
    """
    Standardizes the column names and saves the clean CSV.

    Business Logic:
        Ensures the 'review_text' and 'rating' columns are present for the 
        NLP and Reasoning layers, regardless of the original dataset source.

    Args:
        raw_df (pd.DataFrame): The raw input data.
        output_path (str): Where to save the standardized CSV.
    """
    # 1. Handle specific 3-column headerless format (Polarity, Title, Text)
    if len(raw_df.columns) == 3:
        # Check if the first column name is '1' or '2' (indicates missing headers)
        first_col = str(raw_df.columns[0])
        if first_col in ['1', '2', '0']:
            print("📝 Detected headerless sentiment format. Re-reading with [polarity, title, text]...")
            raw_df = pd.read_csv(output_path, header=None, names=['polarity', 'title', 'text'])
        else:
            # Standardize based on the requested names if they are already present as strings
            raw_df = raw_df.rename(columns={'polarity': 'polarity', 'title': 'title', 'text': 'text'})

    # 2. Map Polarity to Rating and combine Text fields
    if 'polarity' in raw_df.columns:
        # Map: 1 (Negative) -> 1 Star, 2 (Positive) -> 5 Stars
        raw_df['rating'] = raw_df['polarity'].map({1: 1, 2: 5})
    
    if 'title' in raw_df.columns and 'text' in raw_df.columns:
        # Combine title and body text to ensure the NLP engine sees the full context
        raw_df['review_text'] = raw_df['title'].fillna('') + ": " + raw_df['text'].fillna('')

    # 3. Standardize other common column names
    col_mapping = {
        'reviewText': 'review_text',
        'reviews.text': 'review_text',
        'overall': 'rating',
        'reviews.rating': 'rating',
        'Score': 'rating'
    }
    
    # Rename existing columns if they match our mapping
    raw_df = raw_df.rename(columns=col_mapping)

    # 5. Validate and Save
    if 'review_text' in raw_df.columns and 'rating' in raw_df.columns:
        output_df = raw_df[['review_text', 'rating']].dropna()
        output_df.to_csv(output_path, index=False)
        print(f"✅ Schema aligned. Data saved at: {output_path}")
        print(f"🚀 Found {len(output_df)} valid reviews for analysis.")
    else:
        print("❌ Error: Could not find required columns ('review_text', 'rating').")
        print(f"Available columns were: {raw_df.columns.tolist()}")

if __name__ == "__main__":
    prepare_actual_data()