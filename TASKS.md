# Phase-Wise Implementation: Competitor Product Gap Analyzer

## Phase 1: Environment & Data Sourcing
**Goal:** Establish the workspace and acquire a high-quality dataset for analysis.

- [ ] **Task 1.1: Virtual Environment & Secrets**
  - Create a Python 3.10+ virtual environment.
  - Create a `.env` file to store `GROQ_API_KEY`.
  - Install dependencies: `pandas`, `spacy`, `groq`, `python-dotenv`, `matplotlib`, `scikit-learn`.
- [ ] **Task 1.2: Data Acquisition (Downloading the Dataset)**
  - Source a "Product Review" dataset. 
  - **Recommended Source:** [Kaggle - Amazon Product Reviews](https://www.kaggle.com/datasets) or [G2 Software Reviews].
  - **Download Method:** Use `kagglehub` or manual download of a `.csv` containing: `Review Text`, `Rating`, `Product Category`.
  - Save the raw data in a folder named `/data/raw/`.
- [ ] **Task 1.3: Data Inspection**
  - Create a `notebooks/eda.ipynb` to check for missing values and distribution of ratings.

## Phase 2: Classical NLP Preprocessing (The "Filter" Layer)
**Goal:** Use spaCy to clean data and extract linguistic features to save Groq tokens.

- [ ] **Task 2.1: Text Normalization**
  - Script: `src/preprocess.py`.
  - Remove HTML tags, emojis, and non-ASCII characters using Regex.
- [ ] **Task 2.2: Linguistic Extraction (spaCy)**
  - Load `en_core_web_sm`.
  - Extract **Noun Chunks** (Potential Features) and **Adjectives** (Sentiment context).
  - Implement **Lemmatization** to group "crashes" and "crashing" as "crash".
- [ ] **Task 2.3: Dataset Subsetting**
  - Filter for "Opportunity Reviews" (Ratings 1, 2, and 3) to optimize LLM usage.

## Phase 3: Groq LLM Integration & Reasoning
**Goal:** Implement the "Product Architect" reasoning using Groq's high-speed inference.

- [ ] **Task 3.1: Groq Client Setup**
  - Script: `src/llm_engine.py`.
  - Initialize the Groq client using `groq.Groq(api_key=...)`.
  - Set model to `llama3-70b-8192` or `mixtral-8x7b-32768` for best reasoning.
- [ ] **Task 3.2: Prompt Engineering Implementation**
  - **Role-Based:** Define the "Senior Product Manager" persona.
  - **Few-Shot:** Include 2 examples of a review mapping to a JSON gap analysis.
  - **Chain-of-Thought (CoT):** Ask the LLM to "Think step-by-step: 1. Identify the feature mentioned. 2. Identify the specific failure or absence. 3. Categorize the gap."
- [ ] **Task 3.3: Structured Output Parsing**
  - Ensure the Groq response is valid JSON. Implement a retry logic if the JSON is malformed.

## Phase 4: Business Logic & Dashboarding
**Status: COMPLETED**

- [x] **Task 4.1: Gap Scoring Logic**
  - Script: `src/analytics.py`.
  - Calculate `Gap_Score = Frequency_of_Mention * (5 - Average_Rating)`.
- [x] **Task 4.2: Visual Intelligence**
  - Generate a "Product Opportunity Roadmap" bar chart (Top 5 Gaps).
  - Generate a "Sentiment vs. Feature" matrix using Matplotlib.
- [x] **Task 4.3: Executive Summary**
  - Use Groq to synthesize the top 3 high-priority gaps into a executive-style bulleted summary.

## Phase 5: Documentation & Support
**Status: COMPLETED**

- [x] **Task 5.1: Technical Readme**
  - Document the architecture, preprocessing steps, and Groq prompt strategy.
- [x] **Task 5.2: Evaluation Report**
  - Document "Hallucination Rate" (manual check of 20 samples).
  - Record Groq inference latency (Tokens per second).
- [x] **Task 5.3: Presentation Deck**
  - Include the "System Architecture Diagram" and the "Strategic Roadmap" generated in Phase 4.