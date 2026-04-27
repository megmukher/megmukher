import re
import spacy
import pandas as pd
from typing import List, Tuple

# Load spaCy model for the 'Filter' layer
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    raise ImportError("spaCy model 'en_core_web_sm' not found. Run 'python -m spacy download en_core_web_sm'.")

def clean_text(text: str) -> str:
    """
    Removes noise from raw review text using Regex.

    Business Logic:
        Removes HTML, special characters, and extra whitespace to 
        reduce Groq token consumption and noise.

    Args:
        text (str): The raw review string.

    Returns:
        str: Cleaned text.
    """
    if not isinstance(text, str):
        return ""
    
    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    # Remove non-ASCII characters (emojis, etc)
    text = text.encode("ascii", "ignore").decode()
    # Standardize whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def extract_features(text: str) -> List[Tuple[str, str]]:
    """
    Uses spaCy to extract Noun + Adjective pairs and Named Entities.

    Business Logic:
        Distills the review into 'Features' (Nouns) and 'Sentiments' (Adjectives).
        Retains negation words (no, not) to ensure Gaps are accurately identified.

    Args:
        text (str): The cleaned review text.

    Returns:
        List[Tuple[str, str]]: A list of lemmatized feature-attribute pairs.
    """
    doc = nlp(text)
    features = []

    # Custom logic to keep negation words attached to adjectives
    # Example: "not durable" -> ("durable", "not")
    for token in doc:
        if token.pos_ == "ADJ":
            # Check for negation in immediate children
            negation = [child.text.lower() for child in token.children if child.dep_ == "neg"]
            prefix = negation[0] if negation else ""
            
            # Find the noun this adjective modifies
            head = token.head
            if head.pos_ == "NOUN":
                features.append((head.lemma_.lower(), f"{prefix} {token.lemma_.lower()}".strip()))

    return features

def get_lemmatized_text(text: str) -> str:
    """
    Normalizes the text using lemmatization.

    Business Logic:
        Groups similar terms (e.g., 'crashing' and 'crashed') to 
        improve frequency aggregation in Phase 4.

    Args:
        text (str): The cleaned review text.

    Returns:
        str: Lemmatized string.
    """
    doc = nlp(text)
    # Keeping critical stopwords as defined in RULES.md
    return " ".join([token.lemma_.lower() for token in doc if not token.is_stop or token.lemma_ in ["not", "no", "never"]])

def filter_opportunity_reviews(df: pd.DataFrame, rating_col: str = "rating") -> pd.DataFrame:
    """
    Filters the dataset for reviews that likely contain 'Gaps'.

    Business Logic:
        Focuses analysis on 1, 2, and 3-star reviews. 4-5 star reviews usually 
        contain praise, whereas lower ratings pinpoint structural failures 
        or missing features (Opportunity Reviews).

    Args:
        df (pd.DataFrame): The input dataframe.
        rating_col (str): The name of the column containing ratings.

    Returns:
        pd.DataFrame: Subset of reviews with ratings <= 3.
    """
    if rating_col not in df.columns:
        return df
    
    filtered_df = df[df[rating_col] <= 3].copy()
    print(f"🎯 Filtered to {len(filtered_df)} Opportunity Reviews (Rating <= 3).")
    return filtered_df