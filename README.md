# Competitor Product Gap Analyzer

## Strategic Objective
This tool transforms unstructured competitor feedback into a prioritized product roadmap. By combining classical NLP (spaCy) for efficiency with LLM reasoning (Groq/Llama-3), we identify structural "Gaps" where the market is underserved.

## System Workflow
```mermaid
graph TD
    A[Raw Review Data] --> B{spaCy Filter Layer}
    B -->|Noun-Adjective Pairs| C{Groq Reasoning Layer}
    C -->|JSON Analysis| D[Pandas Aggregator]
    D --> E[Interactive Plotly Roadmap]
    D --> F[Executive Strategy Summary]

    style B fill:#f0f,stroke:#333,stroke-width:2px
    style C fill:#69f,stroke:#333,stroke-width:2px
    style E fill:#999,stroke:#333,stroke-width:2px
```

## 1. The Gap Score Formula
We quantify market opportunity using:
**Gap Score = Frequency (F) × Severity (5 - Average Rating)**

- **Frequency:** How many users mentioned this specific gap.
- **Severity:** The inverse of the rating; a 1-star review carries 4x the weight of a 4-star review.

## 2. Hybrid Architecture
1.  **Filter Layer (spaCy):** Normalizes text and extracts Noun+Adjective pairs. This reduces token counts by ~70% and focuses the LLM on relevant features.
2.  **Reasoning Layer (Groq):** Analyzes the distilled features using a Senior Product Manager persona to categorize gaps (e.g., Integration vs. UI/UX).
3.  **Analytics Layer (Pandas/Plotly):** Aggregates insights into an interactive dashboard.

## 3. Setup & Installation
1. `pip install -r requirements.txt`
2. `python -m spacy download en_core_web_sm`
3. Add `GROQ_API_KEY` to your `.env` file.
4. Run `python main.py` to process the raw reviews.

## 4. Prompt Engineering Strategy
- **Few-Shot Learning:** We provide the LLM with 2-3 examples of mapping feedback to JSON categories.
- **Constraint Injection:** The LLM is strictly instructed to ignore price complaints and focus on structural product failures.