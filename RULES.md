# NLP Project Rules & Coding Standards

## 1. Core Principles
- **Business-First:** Every function must contribute to "Actionable Insights." Avoid technical fluff that doesn't help a Product Manager make a decision.
- **Hybrid NLP:** Always use Classical NLP (spaCy) to reduce noise/cost before sending data to the LLM (Gemini).
- **Transparency:** The system must explain *why* a gap was identified (Chain-of-Thought).

## 2. Coding Standards (Python)
- **Typing:** Mandatory type hints for all function signatures.
  - *Good:* `def process_text(input_data: str) -> List[str]:`
- **Documentation:** Every function must have a Google-style docstring explaining:
  - What it does.
  - Args/Returns.
  - The business logic applied.
- **Modularity:** One file, one responsibility. 
  - `preprocess.py` (Cleaning)
  - `nlp_engine.py` (spaCy/NER)
  - `llm_client.py` (Gemini API)
  - `dashboard.py` (Visualization)
- **Error Handling:** Use `try-except` blocks for all API calls and File I/O. Log errors instead of letting the script crash.

## 3. NLP Specific Rules
- **Tokenization:** Always use spaCy's `Doc` object attributes rather than manual string splitting.
- **Preprocessing:** - Retain "Negative" words (not, no, never) during stopword removal, as they are critical for gap analysis.
  - Use Lemmatization over Stemming to maintain business readability.
- **NER:** Filter entities. For this project, prioritize `PRODUCT`, `ORG`, and `GPE`.

## 4. Prompt Engineering Rules
- **Formatting:** All LLM outputs must be requested in **Structured JSON** format for easy parsing into Pandas.
- **No Hallucinations:** If a review is too vague to identify a gap, the LLM must return `"gap_found": false`.
- **Techniques:** - Use **Role Prompting**: "Act as a Product Analytics Expert."
  - Use **Few-Shot**: Provide 2-3 examples of a review and its ideal JSON output in the prompt.

## 5. Security & Environment
- **Secrets:** Never hardcode API Keys. Use `os.getenv` or `dotenv`.
- **Data Privacy:** Assume review data is sensitive; do not print raw PII (Personally Identifiable Information) to the console.

## 6. Project-Specific Logic (Gap Analysis)
- **Gap Categorization:** Use only these categories: `[Missing Feature, UI/UX Friction, Performance/Stability, Integration Gap, Documentation Issue]`.
- **Severity Calculation:** - High Severity: Mentioned in a 1-star review + mentions "switching to a competitor."
  - Low Severity: Mentioned in a 3-star review + "would be nice to have."