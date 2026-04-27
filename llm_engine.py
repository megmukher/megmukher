import os
import json
from typing import Dict, Any, List, Tuple
from groq import Groq
from dotenv import load_dotenv

# Load environment variables for API access
load_dotenv()
model = 'groq/compound'

def format_prompt(raw_text: str, features: List[Tuple[str, str]]) -> str:
    """
    Constructs a structured prompt for the Groq LLM using Few-Shot and CoT.

    Business Logic:
        Translates linguistic features and raw feedback into a prompt that 
        forces the LLM to act as a Product Architect, identifying structural 
        gaps rather than just summarizing sentiment.

    Args:
        raw_text (str): The cleaned review text.
        features (List[Tuple[str, str]]): Extracted feature-sentiment pairs.

    Returns:
        str: The fully formatted prompt.
    """
    # Convert tuples to readable strings for the LLM context
    feature_summary = ", ".join([f"{f} is {s}" for f, s in features])
    
    prompt = f"""
    You are a Senior Product Manager specializing in Business Analytics.
    Analyze the following product review and its extracted NLP features to identify "Product Gaps."

    RULES:
    1. A "Gap" is a missing feature, a UX friction point, or a performance issue.
    2. Categorize the gap ONLY as: [Missing Feature, UI/UX Friction, Performance/Stability, Integration Gap, Documentation Issue].
    3. If the review is too vague to identify a specific gap, set "gap_found" to false.
    4. Ignore complaints purely about price or general customer service.

    FEW-SHOT EXAMPLES:
    - Input: "The app works but there is no dark mode." | Features: (app, works), (mode, no dark)
      Output: {{"gap_found": true, "category": "Missing Feature", "gap_description": "Lack of dark mode UI theme.", "priority": "Low"}}
    
    - Input: "It crashes every time I upload a CSV." | Features: (csv, upload), (it, crashes)
      Output: {{"gap_found": true, "category": "Performance/Stability", "gap_description": "System instability during CSV data ingestion.", "priority": "High"}}

    INPUT TO ANALYZE:
    Review Text: "{raw_text}"
    Linguistic Features: {feature_summary}

    RESPONSE FORMAT:
    Return valid JSON only.
    """
    return prompt

def analyze_gap_with_groq(raw_text: str, features: List[Tuple[str, str]], model: str = model, retries: int = 3) -> Dict[str, Any]:
    """
    Triggers the Groq API to perform the reasoning layer of the pipeline.

    Business Logic:
        The 'Reasoning' layer takes distilled data from spaCy to produce 
        structured strategic insights, reducing noise and token costs.

    Args:
        raw_text (str): Cleaned review text.
        features (List[Tuple[str, str]]): List of Noun-Adjective pairs from preprocess.py.
        model (str): The Groq model ID (defaulting to Llama-3 70B for high reasoning quality).
        retries (int): Number of attempts to get valid JSON if parsing fails.

    Returns:
        Dict[str, Any]: Parsed JSON gap analysis results.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return {"gap_found": False, "error": "Missing API Key"}

    client = Groq(api_key=api_key)
    prompt = format_prompt(raw_text, features)

    for attempt in range(retries + 1):
        try:
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant that outputs only valid JSON for product analysis."
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=model,
                response_format={"type": "json_object"},
            )
            return json.loads(chat_completion.choices[0].message.content)
        except (json.JSONDecodeError, Exception) as e:
            if attempt == retries:
                print(f"❌ Final attempt failed for Groq inference: {e}")
                return {"gap_found": False, "error": "Parsing/API failure"}
            print(f"⚠️ Retry {attempt + 1}/{retries} due to error: {e}")
    return {"gap_found": False}

def generate_executive_summary(gap_report_data: List[Dict[str, Any]], model: str = model) -> str:
    """
    Synthesizes the top high-priority gaps into a professional executive summary.

    Business Logic:
        Uses the 'Reasoning' layer to convert raw statistical aggregations (Gap Scores)
        into a narrative that a CEO or Head of Product can use for quarterly planning.

    Args:
        gap_report_data (List[Dict]): The top aggregated gaps from the analytics module.
        model (str): The Groq model to use for synthesis.

    Returns:
        str: A bulleted executive-style summary.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "Error: Missing API Key for summary generation."

    client = Groq(api_key=api_key)
    
    # Prepare the data for the LLM
    summary_context = json.dumps(gap_report_data, indent=2)
    
    prompt = f"""
    You are an expert MBA Product Consultant. 
    Based on the following aggregated 'Product Gap' data, write a 3-bullet point Executive Summary.
    
    Focus on:
    1. The most critical gap and its impact on customer satisfaction.
    2. A strategic recommendation for the engineering roadmap.
    3. The potential business value of closing these gaps (e.g., market share retention).

    DATA:
    {summary_context}

    Write in a professional, concise tone suitable for an executive presentation.
    """

    try:
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=model,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ Failed to generate executive summary: {str(e)}"