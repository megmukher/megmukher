import os
import pandas as pd
from data_loader import load_review_data, initialize_data_dirs
from preprocess import clean_text, extract_features, filter_opportunity_reviews
from llm_engine import analyze_gap_with_groq, generate_executive_summary
from typing import List, Dict, Any

def main() -> None:
    """
    Orchestrates the full Competitor Gap Analysis pipeline.

    Business Logic:
        1. Initializes project directories for data storage.
        2. Loads raw review data from CSV.
        3. Filters for 'Opportunity Reviews' (1-3 stars) to focus on product gaps.
        4. Executes a hybrid NLP flow: spaCy for feature extraction + Groq for reasoning.
        5. Saves aggregated insights for the Analytics Dashboard.
        6. Generates a strategic executive summary for leadership.
    """
    # 1. Setup environment and paths
    initialize_data_dirs()
    raw_data_path = "data/raw/reviews.csv"
    processed_data_path = "data/processed/gap_results.csv"

    if not os.path.exists(raw_data_path):
        print(f"❌ Error: Raw data not found at {raw_data_path}.")
        print("Please run 'python generate_dummy_data.py' to create a test dataset,")
        print("or place your own 'reviews.csv' in data/raw/ with 'review_text' and 'rating' columns.")
        return

    # 2. Load and Filter Data
    print("📂 Loading review data...")
    df = load_review_data(raw_data_path)
    if df.empty:
        print("⚠️ No data loaded. Exiting pipeline.")
        return

    # Auto-align columns for common datasets (Amazon, Kaggle, etc.)
    column_mapping = {
        'reviewText': 'review_text',
        'reviews.text': 'review_text',
        'overall': 'rating',
        'reviews.rating': 'rating',
        'Score': 'rating',
        'Text': 'review_text'
    }
    # Clean whitespace from headers first
    df.columns = [c.strip() for c in df.columns]
    df = df.rename(columns=column_mapping)
    
    opportunity_df = filter_opportunity_reviews(df)
    
    # Strategy: Process a focused sample for initial strategic verification.
    # Increase sample_size for a full production run.
    sample_size = 250
    sample_df = opportunity_df.head(sample_size) 
    
    results: List[Dict[str, Any]] = []
    print(f"🚀 Analyzing {len(sample_df)} reviews via Groq Reasoning Layer...")
    
    for idx, row in sample_df.iterrows():
        # Accommodate variations in column naming
        text = row.get('review_text') or row.get('text')
        rating = row.get('rating')
        
        if not text:
            print(f"⏩ Skipping row {idx} due to missing text content.")
            continue
            
        # Step A: Filter Layer (Classical NLP via spaCy)
        cleaned = clean_text(text)
        features = extract_features(cleaned)
        
        # Step B: Reasoning Layer (LLM Logic via Groq)
        analysis = analyze_gap_with_groq(cleaned, features)
        
        # Step C: Enrichment - Inject rating back for Gap Score calculation (Freq * (5-Rating))
        analysis['rating'] = rating
        results.append(analysis)
        print(f"✅ Processed {idx + 1}/{len(sample_df)}")
        
    # 3. Save Processed Insights for Dashboarding
    results_df = pd.DataFrame(results)
    results_df.to_csv(processed_data_path, index=False)
    print(f"💾 Strategic insights saved to {processed_data_path}")

    # 4. Generate Strategic Recommendation
    if not results_df.empty and 'gap_found' in results_df.columns:
        valid_gaps = results_df[results_df['gap_found'] == True]
        if not valid_gaps.empty:
            # Aggregate metrics for the Senior PM summary
            summary_data = valid_gaps.groupby('category').agg(
                frequency=('category', 'count'),
                avg_rating=('rating', 'mean')
            ).reset_index().to_dict('records')
            
            executive_summary = generate_executive_summary(summary_data)
            print("\n" + "="*50)
            print("STRATEGIC EXECUTIVE SUMMARY")
            print("="*50)
            print(executive_summary)
            print("="*50)
        else:
            print("🔍 Analysis complete: No structural gaps identified in this sample.")

if __name__ == "__main__":
    main()