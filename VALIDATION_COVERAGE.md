# Survey Question Validation Coverage

## Overview

This document explains which survey questions are validated against ground truth data and why certain questions are included or excluded from validation. The validation process compares synthetic survey responses (generated via SSR methodology) against real-world ground truth data to measure the accuracy of the synthetic data generation system.

---

## Questions in Validation (8-10 questions potentially)

These questions use **Semantic Similarity Rating (SSR)** and have ground truth data available for comparison. They represent numeric/ordinal scales where distribution matching can be meaningfully measured.

**Note**: The validation script searches for these 10 questions (PRPURINT, UNIQNESS, PRVALMNY, LIKBILTY, RELVANCE, EXCITMENT, Understanding, BELVBLTY, PLAYFLNS, INCREMNT) but only validates questions that:
1. Appear in BOTH ground truth and synthetic datasets
2. Have at least 5 responses in each dataset

Typically, 8 questions are validated. PLAYFLNS and INCREMNT may be excluded if they don't meet the above criteria.

### 1. PRPURINT - Purchase Intent (B2)
- **Type**: Single-coded (5-point Likert)
- **Scale**: `likert5_purchase_intent_v1`
- **Question**: "Priced Purchase Intent"
- **Why Validated**: Core KPI for product concept testing. Measures purchase likelihood on ordinal scale (1-5).
- **Validation Metrics**: KL divergence, KS statistic, correlation, mean difference
- **What's Logged**:
  - Raw LLM response (free text reasoning)
  - SSR-generated rating (1-5)
  - Probability distribution across all levels
  - Confidence score for chosen level
  - Formatted response: "(value) label"

### 2. UNIQNESS - Uniqueness (B3)
- **Type**: Single-coded (5-point Likert)
- **Scale**: `likert5_uniqueness_v1`
- **Question**: "Uniqueness"
- **Why Validated**: Measures perceived product differentiation. Critical for understanding market positioning.
- **Current Performance**: KL=0.8689 (worst performer - addressed with Phase 1 fixes)
- **What's Logged**: Same as above (raw response, rating, probabilities, confidence)

### 3. PRVALMNY - Value for Money (B4)
- **Type**: Single-coded (5-point Likert)
- **Scale**: `likert5_value_v1`
- **Question**: "Price Value For Money"
- **Why Validated**: Price perception metric. Includes concept price context in prompt.
- **What's Logged**: Same as above + price context metadata

### 4. LIKBILTY - Likeability (B6)
- **Type**: Single-coded (6-point Likert)
- **Scale**: `likert6_likeability_v1`
- **Question**: "Likeability"
- **Why Validated**: Emotional response metric with 6 levels (including neutral option).
- **Current Performance**: KL=0.5925 (improved with Phase 1 fixes)
- **What's Logged**: Same structure with 6-level probability distribution

### 5. RELVANCE - Relevance (B11)
- **Type**: Single-coded (5-point Likert)
- **Scale**: `likert5_relevance_v1`
- **Question**: "Relevance"
- **Why Validated**: Measures personal relevance/"for people like me" sentiment.
- **Current Performance**: KL=0.2599 (moderate performer)
- **What's Logged**: Same as Purchase Intent structure

###6. EXCITMENT - Excitement (B12)
- **Type**: Single-coded (4-point Likert)
- **Scale**: `likert4_excitement_v1`
- **Question**: "Excitement"
- **Why Validated**: Emotional engagement metric with 4 levels.
- **Current Performance**: KL=0.7272 (addressed with Phase 1 anchor fixes on 2025-12-18)
- **What's Logged**: Same structure with 4-level probability distribution

### 7. BELVBLTY - Believability (B14)
- **Type**: Single-coded (4-point Likert)
- **Scale**: `likert4_believability_v1`
- **Question**: "Believability"
- **Why Validated**: Measures concept credibility on 4-point scale.
- **Current Performance**: KL=0.5015 (moderate performer)
- **What's Logged**: Same structure with 4-level probability distribution

### 8. Understanding (B13)
- **Type**: 9-point slider
- **Scale**: `slider9_understanding_v1`
- **Question**: "Understanding" - how easy to understand the concept (1-9)
- **Why Validated**: Concept comprehension metric on continuous 9-point scale. Has ground truth data available.
- **What's Logged**:
  - Raw LLM response explaining comprehension
  - SSR rating (1-9)
  - 9-point probability distribution
  - Formatted response: "(value) value"

---

## Questions NOT in Validation

These questions are **tracked in the dataset** and responses are **generated and logged**, but they are **NOT included in validation metrics** for the reasons explained below.

### Screener Questions (S1, S2, S4, S5, S8)
- **Examples**: Gender, Age, Category Buyer, Brand Buyers
- **Why Not Validated**:
  - These are demographic/screening variables, not concept responses
  - Used to generate persona characteristics, not to measure them
  - No meaningful "accuracy" metric against ground truth
- **What's Logged**: Persona attributes (gender, age, category participation) stored in metadata
- **Where**: `RespondentData.persona` object and Excel demographic columns

### Conditional Questions (B21, B8, B23)

#### B21 - Barriers (Multi-coded)
- **Type**: Multi-coded selection
- **Condition**: Only shown if B2 (Purchase Intent) ∈ {4, 5} (low intent)
- **Why Not Validated**:
  - Multi-coded question (can select multiple options)
  - No SSR methodology for multi-select
  - Ground truth data may not be structured for distribution comparison
- **What's Logged**:
  - Raw LLM response with reasoning
  - Selected barrier options (comma-separated list)
  - Metadata with array of selected options
- **Where**: Excel column with comma-separated values

#### B8 - Portfolio Incrementality
- **Type**: Single-coded
- **Condition**: Only shown if B7 == "Would buy different scratchcard"
- **Why Not Validated**: Conditional/niche question with limited ground truth coverage
- **What's Logged**: Selected option and raw response

#### B23 - Occasions (Multi-coded)
- **Type**: Multi-coded selection
- **Condition**: Only shown if B22 != "Definitely would not"
- **Why Not Validated**: Multi-select question without SSR methodology
- **What's Logged**: Selected occasions (comma-separated), raw response

### Binary Questions (B7 - Increment)
- **Type**: Binary (Yes/No)
- **Scale**: `binary_increment_v1`
- **Question**: "Increment" - would buy this or switch to different scratchcard?
- **Why Not Validated**:
  - Binary outcome lacks distributional richness for meaningful KL/KS metrics
  - Ground truth data may not be available or structured correctly
- **What's Logged**:
  - Raw LLM reasoning
  - SSR rating result (maps to Yes/No)
  - Probability distribution (2-point)
  - Formatted response
- **Where**: Excel with formatted binary response


### Open-Ended Text Questions (B15, B16)

#### B15 - Likes Open
- **Type**: Open text
- **Question**: "What do you like about this concept?"
- **Why Not Validated**:
  - Free-form text with no numeric scale
  - Cannot use distribution metrics (KL, KS, correlation)
  - Would require NLP/semantic similarity metrics (different methodology)
- **What's Logged**:
  - Full raw LLM response (free text)
  - Post-processed formatted response (empty string if "nothing" detected)
- **Where**: Excel column with full text response

#### B16 - Dislikes Open
- **Type**: Open text
- **Question**: "What do you dislike about this concept?"
- **Why Not Validated**: Same reasons as B15
- **What's Logged**: Same as B15 (raw and formatted text)

### Highlighter Questions (B17, B18)
- **B17**: Highlighter_drivers (single-coded)
- **B18**: Highlighter_barriers (single-coded)
- **Why Not Validated**:
  - May lack ground truth data
  - May not use SSR methodology (question type unclear in questionnaire.json)
- **What's Logged**: If implemented, logged as selected options

### Imagery/Attribute Questions (B20)
- **Type**: Single-coded (likely multi-select in practice)
- **Question**: "Imagery" - brand/product associations
- **Why Not Validated**:
  - Likely multi-select or complex attribute battery
  - May not have ground truth or SSR scale defined
- **What's Logged**: Selected imagery attributes if implemented

### Gift-Related Questions (B22, B24)

#### B22 - Would Buy as Gift
- **Type**: Single-coded (5-point Likert)
- **Scale**: `likert5_gift_v1`
- **Condition**: Only shown if B2 ∈ {1, 2, 3} (positive purchase intent)
- **Why Not Validated**:
  - Conditional question with limited coverage
  - May not have sufficient ground truth data
- **What's Logged**:
  - SSR rating with probabilities
  - Formatted Likert response

#### B24 - Would Be Pleased with Gift
- **Type**: Single-coded (5-point Likert)
- **Scale**: `likert5_pleased_v1`
- **Why Not Validated**:
  - May lack ground truth data
  - Not included in current validation question list
- **What's Logged**: SSR rating with probabilities

### Introductory/Navigation Questions (B1)
- **B1**: Concept intro
- **Why Not Validated**: Not a question - just introduces the concept
- **What's Logged**: Nothing (navigation element only)

---

## What Gets Logged in Dataset

### For ALL Questions (Validated + Non-Validated)

**Excel Output** (`data/synthetic/*.xlsx`):
- Respondent ID
- Persona demographics (gender, age, region)
- Concept assignments
- **All question responses** in formatted columns:
  - Validated questions: `Concept N: (QUESTION) Name` with formatted response "(value) label"
  - Non-validated questions: Same column format with appropriate response type
  - Open-ended: Full text responses
  - Multi-coded: Comma-separated selections

**Metadata** (`data/synthetic/metadata_*.json`):
- Generation timestamp
- Model configuration (LLM provider, model, temperature)
- Embedding model details
- Number of respondents, concepts, questions asked
- Random seed for reproducibility

### For SSR-Based Questions (Includes Non-Validated SSR Questions)

**RespondentData Object** (in-memory, accessible via Python):
```python
{
  'question_id': 'B12',
  'raw_response': "This concept is engaging and catches my attention...",
  'formatted_response': "(2) Somewhat exciting",
  'rating_result': {
    'chosen_level_value': 2,
    'chosen_level_index': 1,
    'chosen_level_label': 'Somewhat exciting',
    'probabilities': [0.15, 0.68, 0.12, 0.05],  # PMF across all levels
    'raw_similarities': [0.72, 0.89, 0.65, 0.51],  # Cosine similarities
    'scale_id': 'likert4_excitement_v1',
    'embedding_model_id': 'text-embedding-3-small',
    'timestamp': '2025-12-18T10:30:45',
    'debug_info': {...}  # If return_debug_info=True
  },
  'metadata': {
    'scale_id': 'likert4_excitement_v1',
    'confidence': 0.68
  }
}
```

### For Open-Ended Questions

**Logged**:
- Raw LLM response (full text)
- Formatted response (empty string if "nothing" detected)
- No rating_result (not applicable)

### For Multi-Coded Questions

**Logged**:
- Raw LLM response (reasoning about selections)
- Formatted response (comma-separated options)
- Metadata with array of selected options

---

## Validation Process

### What Validation Does

**For the 7 validated questions:**

1. **Loads Ground Truth Data**: Real survey responses from `data/parsed/ground_truth.xlsx`
2. **Loads Synthetic Data**: Generated responses from `data/synthetic/*.xlsx`
3. **Reshapes to Long Format**: Converts wide format to respondent-concept-question-value records
4. **Computes Distribution Metrics**:
   - **KL Divergence**: Measures distribution mismatch (lower = better, <0.05 = excellent)
   - **JS Divergence**: Symmetric version of KL
   - **Chi-squared**: Tests if distributions differ significantly
   - **KS Statistic**: Measures max difference in CDFs (lower = better)
   - **Mean Absolute Error**: Difference in mean responses
   - **Correlation**: Between ground truth and synthetic means
   - **Correlation Attainment**: % of human test-retest reliability achieved (target >85%)

5. **Outputs**:
   - `data/validation/validation_metrics.csv`: Per-question metrics
   - `data/validation/validation_report.txt`: Text summary
   - `data/validation/metric_dashboard.png`: Visual dashboard (if visualization tools available)
   - `data/validation/kl_ranking.png`: Question performance ranking

### What Validation Does NOT Do

- **Does not validate open-ended text**: No semantic similarity or NLP-based metrics
- **Does not validate multi-coded selections**: No methodology for multi-select distribution matching
- **Does not validate conditional questions**: Limited coverage makes metrics unreliable
- **Does not validate binary questions**: Included in logging but excluded from validation (may be added in future)
- **Does not validate demographics**: These are inputs to persona generation, not outputs to measure

---

## How to Extend Validation Coverage

### To Add a Question to Validation:

1. **Ensure SSR Scale Exists**: Question must use Semantic Similarity Rating with defined scale in `src/scales/registry.py`
2. **Verify Ground Truth Data**: Question column must exist in `data/parsed/ground_truth.xlsx` with matching question code
3. **Update Validation Script**: Add question code to validation question list in `run_validation.py` (lines 43-45, 79-81)
4. **Check Column Name Mapping**: Ensure question code matches between:
   - `questionnaire.json` (e.g., "B12")
   - Ground truth column names (e.g., "(EXCITMENT) Excitement - 2 CZ ConceptName")
   - Synthetic column names (e.g., "Concept N: (EXCITMENT) Excitement")
   - Validation script question list (e.g., "EXCITMENT")

### To Add Multi-Coded or Open-Ended Validation:

1. **Multi-Coded**: Would require new methodology (e.g., Jaccard similarity on selected sets, category distribution matching)
2. **Open-Ended**: Would require NLP metrics (e.g., embedding similarity, sentiment analysis, topic modeling)
3. **Both**: Create separate validation module and metrics CSV

---

## Summary Table

| Question ID | Question Name | Type | Scale | Validated? | Logged? | Why Not Validated (if applicable) |
|-------------|---------------|------|-------|------------|---------|-----------------------------------|
| **S1** | Gender | Demo | - | ❌ | ✅ | Demographic input, not concept response |
| **S2** | Age | Demo | - | ❌ | ✅ | Demographic input, not concept response |
| **S4** | Category Buyer | Demo | - | ❌ | ✅ | Screening variable |
| **S5** | Category Non Rejector | Demo | - | ❌ | ✅ | Screening variable |
| **S8** | Brand Buyers | Demo | - | ❌ | ✅ | Screening variable |
| **B1** | Concept intro | Nav | - | ❌ | ❌ | Navigation element |
| **B2** | Purchase Intent (PRPURINT) | Likert-5 | likert5_purchase_intent_v1 | ✅ | ✅ | - |
| **B21** | Barriers | Multi | multiselect_barriers_v1 | ❌ | ✅ | Multi-select, no SSR distribution matching |
| **B3** | Uniqueness (UNIQNESS) | Likert-5 | likert5_uniqueness_v1 | ✅ | ✅ | - |
| **B4** | Value for Money (PRVALMNY) | Likert-5 | likert5_value_v1 | ✅ | ✅ | - |
| **B6** | Likeability (LIKBILTY) | Likert-6 | likert6_likeability_v1 | ✅ | ✅ | - |
| **B7** | Increment (INCREMNT) | Binary | binary_increment_v1 | ❌ | ✅ | Binary (may be added in future) |
| **B8** | Portfolio Incrementality | Single | - | ❌ | ✅ | Conditional with limited coverage |
| **B11** | Relevance (RELVANCE) | Likert-5 | likert5_relevance_v1 | ✅ | ✅ | - |
| **B12** | Excitement (EXCITMENT) | Likert-4 | likert4_excitement_v1 | ✅ | ✅ | - |
| **B13** | Understanding | Slider-9 | slider9_understanding_v1 | ✅ | ✅ | - |
| **B14** | Believability (BELVBLTY) | Likert-4 | likert4_believability_v1 | ✅ | ✅ | - |
| **B15** | Likes Open | Open Text | - | ❌ | ✅ | Free text, requires NLP metrics |
| **B16** | Dislikes Open | Open Text | - | ❌ | ✅ | Free text, requires NLP metrics |
| **B17** | Highlighter_drivers | Single | - | ❌ | ✅ | May lack ground truth/SSR scale |
| **B18** | Highlighter_barriers | Single | - | ❌ | ✅ | May lack ground truth/SSR scale |
| **B20** | Imagery | Single/Multi | - | ❌ | ✅ | Complex attribute battery |
| **B22** | Would buy as gift | Likert-5 | likert5_gift_v1 | ❌ | ✅ | Conditional with limited coverage |
| **B23** | Occasions | Multi | multiselect_occasions_v1 | ❌ | ✅ | Multi-select, no SSR distribution matching |
| **B24** | Would be pleased with gift | Likert-5 | likert5_pleased_v1 | ❌ | ✅ | May lack ground truth data |

**Legend**:
- ✅ = Yes
- ❌ = No
- Demo = Demographic/Screening
- Nav = Navigation
- Multi = Multi-coded
- Single = Single-coded
- Binary = Yes/No question

---

## Key Takeaways

1. **8 questions are validated** because they:
   - Use SSR methodology with defined scales
   - Have ground truth data available
   - Represent ordinal/numeric distributions suitable for KL/KS metrics
   - Are core KPIs for concept testing

2. **All questions are logged** in the dataset (Excel + metadata), regardless of validation status

3. **Non-validated questions are excluded** because they:
   - Are demographics/screening (inputs, not outputs)
   - Use multi-select (no SSR distribution matching methodology)
   - Are open-ended text (requires different NLP-based metrics)
   - Are conditional with limited ground truth coverage
   - May lack ground truth data or SSR scales

4. **Validation focuses on distributional accuracy** using statistical metrics (KL divergence, correlation attainment) to measure how well synthetic Likert-scale responses match real survey distributions

5. **Extending validation** requires: (a) SSR scale definition, (b) ground truth data, (c) appropriate validation methodology for the question type
