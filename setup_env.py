import os
import spacy
from groq import Groq
from dotenv import load_dotenv

def verify_spacy_model(model_name: str = "en_core_web_sm") -> bool:
    """
    Verifies if the required spaCy model is installed and loadable.

    Business Logic:
        Ensures the 'Filter' layer has the linguistic data needed for 
        Noun/Adjective extraction before processing competitor reviews.

    Args:
        model_name (str): The name of the spaCy model to verify.

    Returns:
        bool: True if the model is ready, False otherwise.
    """
    try:
        nlp = spacy.load(model_name)
        print(f"✅ spaCy model '{model_name}' verified successfully.")
        return True
    except OSError:
        print(f"❌ spaCy model '{model_name}' not found.")
        print(f"Run: python -m spacy download {model_name}")
        return False

def verify_groq_connectivity() -> bool:
    """
    Verifies connectivity to the Groq API using the key stored in .env.

    Business Logic:
        Validates that the 'Reasoning' layer is accessible to perform 
        high-speed gap analysis and JSON categorization.

    Returns:
        bool: True if the API call succeeds, False otherwise.
    """
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("❌ GROQ_API_KEY not found in .env file.")
        return False

    try:
        client = Groq(api_key=api_key)
        # Simple call to list models to verify key validity without high token cost
        client.models.list()
        print("✅ Groq API connectivity verified successfully.")
        return True
    except Exception as e:
        print(f"❌ Groq API connection failed: {e}")
        return False

def main() -> None:
    """
    Orchestrates the environment setup verification.

    Business Logic:
        Standardized entry point to confirm technical readiness for 
        Phase 1 of the Competitor Gap Analyzer.
    """
    print("--- Environment Verification ---")
    
    spacy_ok = verify_spacy_model()
    groq_ok = verify_groq_connectivity()

    if spacy_ok and groq_ok:
        print("\n🚀 Environment is fully prepared for Phase 2: Preprocessing.")
    else:
        print("\n⚠️ Environment setup incomplete. Please check the errors above.")

if __name__ == "__main__":
    main()