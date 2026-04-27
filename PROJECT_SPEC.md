# Project Specification: Competitor Product Gap Analyzer

## 1. Project Overview
**Role:** AI Product Architect & NLP Engineer
**Objective:** Build a high-impact NLP pipeline that analyzes competitor product reviews to identify "Gaps" (missing features, UX friction, and unmet user needs) to inform product strategy.
**Tech Stack:** - Python 3.10+
- VS Code + Gemini Code Assist
- spaCy (en_core_web_sm) for Classical NLP
- Google Gemini API (gemini-1.5-flash) for Reasoning
- Pandas for Data Management

## 2. System Architecture & Data Flow
The system follows a 4-stage modular pipeline:

1. **Ingestion:** Loading raw review data (CSV/JSON).
2. **Preprocessing (Classical NLP):**
   - Text cleaning (Regex).
   - POS Tagging & NER (spaCy) to identify nouns (features) and adjectives (sentiments).
   - Lemmatization to normalize terminology.
3. **Reasoning Layer (LLM):**
   - Role-based prompting (Product Manager Persona).
   - Chain-of-Thought (CoT) to categorize the "Gap Type."
   - Few-shot prompting for consistent JSON formatting.
4. **Insight Layer:**
   - Severity scoring and frequency aggregation.
   - Strategic summary generation.



## 3. Data Schema
The input data should follow this structure:
- `review_id`: Unique identifier.
- `text`: The raw user comment.
- `rating`: Numerical score (1-5).
- `metadata`: Date, Platform, or Version.

## 4. Implementation Tasks for Gemini Code Assist

### Task 1: NLP Preprocessing Module (`src/preprocess.py`)
- Load spaCy model.
- Define a function `clean_text(text: str)` to remove noise.
- Define a function `extract_features(text: str)` to return Noun+Adjective pairs and Named Entities.
- Normalize tokens using lemmatization.

### Task 2: LLM Analysis Module (`src/analyzer.py`)
- Initialize Gemini API client using environment variables.
- Design a prompt template that takes `extracted_features` and `raw_text`.
- Ensure output is structured JSON: `{"category": "", "gap_description": "", "priority": ""}`.

### Task 3: Aggregation & Logic (`main.py`)
- Orchestrate the flow from CSV -> spaCy -> Gemini.
- Calculate a 'Product Gap Score' using `Frequency * (5 - Rating)`.

## 5. Coding Standards & Constraints
- **Functional Programming:** Write pure functions for text transformation.
- **Error Handling:** Gracefully handle API timeouts or malformed JSON from the LLM.
- **Security:** Use a `.env` file for API keys. NEVER hardcode keys.
- **Readability:** Use Python type hints for all function signatures.

## 6. Prompt Engineering Strategy (For Reference)
- **Role:** "You are an expert MBA Product Consultant."
- **Instruction:** "Analyze the provided text and extracted NLP features to find what is MISSING from the product."
- **Constraint:** "If the user is only complaining about price or a known bug, categorize it as 'Noise' unless it represents a structural gap."