# Ground Truth to Synthetic Data Mapping

## Overview

This document provides a comprehensive mapping between the **Ground Truth dataset** (real survey responses) and the **Synthetic dataset** (SSR-generated responses). It ensures all data fields are properly captured and aligned for validation.

---

## Data Sources

### Ground Truth Data
- **File**: `source docs/KAP400232611_Respondent_Data_Tech Enabled CZ.xlsx`
- **Format**: Excel (wide format with one row per respondent)
- **Rows**: 400 respondents
- **Columns**: 227 columns
- **Structure**: Each concept-question combination has its own column
  - Column naming: `"(QUESTION_CODE) Question Name - N REGION ConceptName"`
  - Example: `"(PRPURINT) PRICED PURCHASE INTENT - 2 CZ Concept A"`

### Synthetic Data
- **Files**: `data/synthetic/synthetic_data_*resp_*.xlsx`
- **Format**: Excel (wide format with one row per respondent)
- **Structure**: Each concept has a block of columns
  - Column naming: `"Concept N: (QUESTION_CODE) Question Name"`
  - Example: `"Concept 1: (PRPURINT) PRICED PURCHASE INTENT"`

---

## Column Mapping Tables

### 1. Respondent Identifiers

| Ground Truth Column | Synthetic Column | Type | Notes |
|---------------------|------------------|------|-------|
| `SERIAL` | `SERIAL` | int | Respondent unique ID |
| `DATE` | `DATE` | int | Survey completion date (YYYYMMDD) |

**Mapping**: Direct 1:1 copy

---

### 2. Demographics / Screener Questions

#### Gender

| Ground Truth Column | Synthetic Column | Type | Values | Validated? |
|---------------------|------------------|------|---------|-----------|
| `(SEX) SEX` | `Gender` | str | "Male", "Female" | ❌ (demographic) |
| - | `(SEX) SEX` | str | Formatted version | ❌ (demographic) |

**Mapping**:
- Persona attribute → `Gender` column
- Also output as formatted `(SEX) SEX` column

#### Age

| Ground Truth Column | Synthetic Column | Type | Values | Validated? |
|---------------------|------------------|------|---------|-----------|
| `(AGEQUOTA) AGEBANDS` | `AGE` | str | Age range (e.g., "25-34") | ❌ (demographic) |
| - | `(AGEQUOTA) AGEBANDS` | str | Formatted version | ❌ (demographic) |

**Mapping**:
- Persona attribute → `AGE` column
- Also output as formatted `(AGEQUOTA) AGEBANDS` column

#### Other Screeners

| Ground Truth Column | Synthetic Column | Question | Validated? |
|---------------------|------------------|----------|-----------|
| `(OCCUPATION_SCR) OCCUPATION SCREENER` | `(OCCUPATION_SCR) OCCUPATION SCREENER` | S3 (inferred) | ❌ |
| `(GROUPFMR) SAMPLE TYPE` | `(GROUPFMR) SAMPLE TYPE` | - | ❌ |
| `(CATBUYER) PRODUCTS / SERVICES BOUGHT` | `(CATBUYER) PRODUCTS / SERVICES BOUGHT` | S4 | ❌ |
| `(CATNREJ) WOULD NEVER SPEND MONEY ON` | `(CATNREJ) WOULD NEVER SPEND MONEY ON` | S5 | ❌ |
| `(SCPLAYER) SC PLAYER TYPE` | `(SCPLAYER) SC PLAYER TYPE` | S8 | ❌ |
| `(BRDBUY) BRANDS BOUGHT` | `(BRDBUY) BRANDS BOUGHT` | S8 (related) | ❌ |

**Mapping**: Direct mapping from persona attributes to screener columns

---

### 3. Concept-Level Questions (Repeated for Each Concept)

**Important**: Ground truth uses format `"(QUESTION) Name - N REGION ConceptName"` while synthetic uses `"Concept N: (QUESTION) Name"`

#### 3.1 VALIDATED Questions (8 questions)

##### Purchase Intent (PRPURINT - B2)

| Ground Truth | Synthetic | Scale | Validated? |
|--------------|-----------|-------|------------|
| `(PRPURINT) PRICED PURCHASE INTENT - 1 CZ ConceptA` | `Concept 1: (PRPURINT) PRICED PURCHASE INTENT` | Likert-5 | ✅ |
| `(PRPURINT) PRICED PURCHASE INTENT - 2 CZ ConceptB` | `Concept 2: (PRPURINT) PRICED PURCHASE INTENT` | Likert-5 | ✅ |
| ...concept 3-8... | ...concepts 3-8... | Likert-5 | ✅ |

**Format**:
- Ground Truth: Numeric value (1-5) or formatted `"(N) Label"`
- Synthetic: `"(N) Label"` format (e.g., `"(3) Might or might not"`
)
**Question Code**: `PRPURINT`
**Validation**: KL divergence, KS statistic, correlation

##### Uniqueness (UNIQNESS - B3)

| Ground Truth | Synthetic | Scale | Validated? |
|--------------|-----------|-------|------------|
| `(UNIQNESS) UNIQUENESS - 1 CZ ConceptA` | `Concept 1: (UNIQNESS) UNIQUENESS` | Likert-5 | ✅ |
| `(UNIQNESS) UNIQUENESS - 2 CZ ConceptB` | `Concept 2: (UNIQNESS) UNIQUENESS` | Likert-5 | ✅ |
| ...concept 3-8... | ...concepts 3-8... | Likert-5 | ✅ |

**Format**: Same as Purchase Intent
**Question Code**: `UNIQNESS`
**Current Performance**: KL=0.8689 (improved with Phase 1 fix)

##### Value for Money (PRVALMNY - B4)

| Ground Truth | Synthetic | Scale | Validated? |
|--------------|-----------|-------|------------|
| `(PRVALMNY) VALUE FOR MONEY - 1 CZ ConceptA` | `Concept 1: (PRVALMNY) VALUE FOR MONEY` | Likert-5 | ✅ |
| ...concept 2-8... | ...concepts 2-8... | Likert-5 | ✅ |

**Question Code**: `PRVALMNY`

##### Likeability (LIKBILTY - B6)

| Ground Truth | Synthetic | Scale | Validated? |
|--------------|-----------|-------|------------|
| `(LIKBILTY) LIKEABILITY - 1 CZ ConceptA` | `Concept 1: (LIKBILTY) LIKEABILITY` | Likert-6 | ✅ |
| ...concept 2-8... | ...concepts 2-8... | Likert-6 | ✅ |

**Format**: 6-point scale (1-6)
**Question Code**: `LIKBILTY`
**Current Performance**: KL=0.5925

##### Relevance (RELVANCE - B11)

| Ground Truth | Synthetic | Scale | Validated? |
|--------------|-----------|-------|------------|
| `(RELVANCE) RELEVANCE - 1 CZ ConceptA` | `Concept 1: (RELVANCE) RELEVANCE` | Likert-5 | ✅ |
| ...concept 2-8... | ...concepts 2-8... | Likert-5 | ✅ |

**Question Code**: `RELVANCE`

##### Excitement (EXCITMENT - B12)

| Ground Truth | Synthetic | Scale | Validated? |
|--------------|-----------|-------|------------|
| `(EXCITMENT) EXCITEMENT - 1 CZ ConceptA` | `Concept 1: (EXCITMENT) EXCITEMENT` | Likert-4 | ✅ |
| ...concept 2-8... | ...concepts 2-8... | Likert-4 | ✅ |

**Format**: 4-point scale (1-4)
**Question Code**: `EXCITMENT`
**Current Performance**: KL=0.7272 (improved with Phase 1 fix on 2025-12-18)

##### Believability (BELVBLTY - B14)

| Ground Truth | Synthetic | Scale | Validated? |
|--------------|-----------|-------|------------|
| `(BELVBLTY) BELIEVEABILITY - 1 CZ ConceptA` | `Concept 1: (BELVBLTY) BELIEVEABILITY` | Likert-4 | ✅ |
| ...concept 2-8... | ...concepts 2-8... | Likert-4 | ✅ |

**Format**: 4-point scale (1-4)
**Question Code**: `BELVBLTY`
**Note**: Spelling inconsistency in column names (BELIEVEABILITY vs BELIEVABILITY)

##### Understanding (B13)

| Ground Truth | Synthetic | Scale | Validated? |
|--------------|-----------|-------|------------|
| `Understanding Other Category - 1 CZ ConceptA` | `Concept 1: Understanding Other Category` | Slider-9 | ✅ |
| ...concept 2-8... | ...concepts 2-8... | Slider-9 | ✅ |

**Format**: Numeric value 1-9
**Question Code**: `Understanding` (no parenthetical code in GT)
**Note**: GT column name does NOT follow standard `(CODE)` format

---

#### 3.2 NON-VALIDATED Questions (Tracked but not validated)

##### Barriers (BARRIERS - B21)

| Ground Truth | Synthetic | Type | Validated? |
|--------------|-----------|------|------------|
| `(BARRIERS) BARRIERS TO PURCHASE - 1 CZ ConceptA` | `Concept 1: (BARRIERS) BARRIERS TO PURCHASE` | Multi-coded | ❌ |
| ...concept 2-8... | ...concepts 2-8... | Multi-coded | ❌ |

**Format**:
- Ground Truth: May contain multiple selections or text
- Synthetic: Comma-separated selected options
**Condition**: Only shown if Purchase Intent ∈ {4, 5}
**Why Not Validated**: Multi-select question, no SSR distribution matching methodology

##### Increment (INCREMNT - B7)

| Ground Truth | Synthetic | Type | Validated? |
|--------------|-----------|------|------------|
| `(INCREMNT) BUY INSTEAD IF NOT AVAILABLE - 1 CZ ConceptA` | `Concept 1: (INCREMNT) BUY INSTEAD IF NOT AVAILABLE` | Binary | ❌ |
| ...concept 2-8... | ...concepts 2-8... | Binary | ❌ |

**Format**: Binary choice (Would buy this / Would buy different scratchcard / Would not buy)
**Why Not Validated**: Binary question excluded from current validation set

##### Playfulness (PLAYFLNS - B11a)

| Ground Truth | Synthetic | Type | Validated? |
|--------------|-----------|------|------------|
| `(PLAYFLNS) PLAYFULNESS - 1 CZ ConceptA` | `Concept 1: (PLAYFLNS) PLAYFULNESS` | Likert-5 | ❌ |
| ...concept 2-8... | ...concepts 2-8... | Likert-5 | ❌ |

**Format**: 5-point Likert scale
**Why Not Validated**: Not included in validation question list (may lack ground truth or not prioritized)

##### Likes (LIKES_STD - B15)

| Ground Truth | Synthetic | Type | Validated? |
|--------------|-----------|------|------------|
| `Likes - 1 CZ ConceptA` (inferred) | `Concept 1: (LIKES_STD) LIKES` | Open text | ❌ |
| ...concept 2-8... | ...concepts 2-8... | Open text | ❌ |

**Format**: Free-text response
**Why Not Validated**: Open-ended text requires NLP metrics, not statistical distribution metrics

##### Dislikes (B16)

| Ground Truth | Synthetic | Type | Validated? |
|--------------|-----------|------|------------|
| `Dislikes - 1 CZ ConceptA` (inferred) | `Concept 1: DISLIKES` | Open text | ❌ |
| ...concept 2-8... | ...concepts 2-8... | Open text | ❌ |

**Format**: Free-text response
**Why Not Validated**: Open-ended text requires NLP metrics

##### Gift Questions (B22, B23, B24)

| Ground Truth | Synthetic | Type | Validated? |
|--------------|-----------|------|------------|
| `WOULD BUY AS GIFT - 1 CZ ConceptA` (inferred) | `Concept 1: WOULD BUY AS GIFT` | Likert-5 | ❌ |
| `OCCASIONS - 1 CZ ConceptA` (inferred) | `Concept 1: OCCASIONS` | Multi-select | ❌ |
| `PLEASED WITH GIFT - 1 CZ ConceptA` (inferred) | `Concept 1: PLEASED WITH GIFT` | Likert-5 | ❌ |

**Why Not Validated**: Conditional questions with limited coverage, may lack sufficient ground truth data

---

## Concept Assignment Mapping

### Ground Truth Structure
- Each respondent sees multiple concepts (typically 3 concepts per respondent)
- Concepts are identified by region code and name in column suffix:
  - `"- 1 CZ Concept A"`
  - `"- 2 CZ Concept B"`
  - etc.

### Synthetic Structure
- Each respondent is randomly assigned 3 concepts (configurable via `--concepts-per-resp`)
- Concepts are numbered sequentially:
  - `"Concept 1: ..."`
  - `"Concept 2: ..."`
  - `"Concept 3: ..."`
- Concept metadata stored in:
  - `Concept N: Dummy: Position` - position in survey
  - `Concept N: Concept ID` - which concept was shown (maps to parsed concepts.json)

---

## Data Reshaping for Validation

### Long Format Transformation

Both datasets are reshaped from **wide format** (one row per respondent) to **long format** (one row per respondent-concept-question) for validation.

#### Ground Truth Long Format
```
respondent_id | concept        | question   | value
2             | 2 CZ ConceptB | PRPURINT   | 3
2             | 2 CZ ConceptB | UNIQNESS   | 4
2             | 2 CZ ConceptB | EXCITMENT  | 2
```

#### Synthetic Long Format
```
respondent_id | concept    | question   | value
1001          | Concept 2  | PRPURINT   | 3
1001          | Concept 2  | UNIQNESS   | 4
1001          | Concept 2  | EXCITMENT  | 2
```

**Extraction Logic** (see `run_validation.py`):
- Ground Truth: Extract question code from `"(QUESTION) Name - N REGION ConceptName"`
- Synthetic: Extract question code from `"Concept N: (QUESTION) Name"`
- Both: Parse numeric value from formatted responses like `"(3) Label"` using `extract_numeric()` function

---

## Value Format Mapping

### Likert Scale Questions

| Format | Example | How to Parse |
|--------|---------|--------------|
| Ground Truth (numeric) | `3` | Direct numeric value |
| Ground Truth (formatted) | `"(3) Might or might not"` | Extract number between `(` and `)` |
| Synthetic | `"(3) Might or might not"` | Extract number between `(` and `)` |

**Parsing Function**: `extract_numeric(val)` in `run_validation.py`

```python
def extract_numeric(val):
    if val_str.startswith('(') and ')' in val_str:
        return int(val_str.split(')')[0][1:])
    return float(val_str)
```

### Binary Questions

| Value | Ground Truth | Synthetic |
|-------|--------------|-----------|
| Yes | `"Yes"` or `1` | `"(1) Yes"` |
| No | `"No"` or `2` | `"(2) No"` |

### Open Text Questions

| Type | Ground Truth | Synthetic |
|------|--------------|-----------|
| Text response | Free text | Free text |
| Empty/Nothing | Empty or "Nothing" | Empty string `""` |

### Multi-Coded Questions

| Format | Ground Truth | Synthetic |
|--------|--------------|-----------|
| Multiple selections | Various formats (semicolon-separated, etc.) | Comma-separated: `"Option 1, Option 2"` |

---

## Special Column Mappings

### Inertia / Position Columns

| Ground Truth | Synthetic | Purpose |
|--------------|-----------|---------|
| `Inertia` (if present) | `Inertia` | Carryover from previous question |
| - | `Concept N: Dummy: Position` | Concept position in survey (1, 2, 3) |

### Concept Identification

| Ground Truth | Synthetic | Purpose |
|--------------|-----------|---------|
| Concept name in column suffix (e.g., "Concept A") | `Concept N: Concept ID` | Which concept was shown |
| Region code in column suffix (e.g., "CZ") | Stored in metadata | Geographic region |

---

## Missing/Extra Columns

### Columns in Ground Truth but NOT in Synthetic

These may exist in GT but are not generated by the synthetic system:

1. **Portfolio Incrementality** (B8) - conditional on B7
2. **Highlighter questions** (B17, B18) - may not be implemented
3. **Imagery** (B20) - may not be implemented
4. **Regional/quota columns** - specific to real survey logistics

### Columns in Synthetic but NOT in Ground Truth

These are generated by the synthetic system but may not have GT equivalents:

1. **Stores pri** - internal parameter
2. **Metadata columns** - generation details stored in separate JSON file

---

## Validation Question List

The validation script (`run_validation.py` lines 43-45 and 79-81) explicitly lists which questions to validate:

```python
if not any(q in col for q in ['PRPURINT', 'UNIQNESS', 'PRVALMNY', 'LIKBILTY',
                              'RELVANCE', 'EXCITMENT', 'Understanding', 'BELVBLTY',
                              'PLAYFLNS', 'INCREMNT']):
    continue
```

**Potentially Validated** (up to 10 questions):
1. PRPURINT
2. UNIQNESS
3. PRVALMNY
4. LIKBILTY
5. RELVANCE
6. EXCITMENT
7. Understanding
8. BELVBLTY
9. PLAYFLNS (if present in both datasets with ≥5 responses)
10. INCREMNT (if present in both datasets with ≥5 responses)

**Validation Criteria**: Questions must:
- Appear in both GT and synthetic datasets
- Have ≥5 responses in each dataset
- Pass the question filter in `run_validation.py` (lines 43-45, 79-81)

**Typically Validated**: 8 questions (PLAYFLNS and INCREMNT often excluded due to insufficient data or missing from one dataset)

**Tracked but Not Validated**:
- BARRIERS
- LIKES_STD
- DISLIKES
- Gift questions

---

## Data Alignment Checklist

### Pre-Validation Checks

- [ ] Ground truth file exists: `source docs/KAP400232611_Respondent_Data_Tech Enabled CZ.xlsx`
- [ ] Synthetic data exists: `data/synthetic/synthetic_data_*.xlsx`
- [ ] Column name formats match expected patterns:
  - GT: `"(CODE) Name - N REGION Concept"`
  - Synthetic: `"Concept N: (CODE) Name"`
- [ ] Question codes are consistent between datasets
- [ ] Numeric value extraction works correctly (test with formatted responses)
- [ ] All 8 validated questions have data in both datasets

### Post-Generation Checks

- [ ] All respondents have expected number of concepts (default: 3)
- [ ] Concept assignment is random and balanced
- [ ] No missing values in validated questions (except conditionally skipped)
- [ ] Value ranges match scale definitions (e.g., Likert-5 has values 1-5)
- [ ] Demographic distributions match target quotas (if applicable)

---

## Common Issues and Solutions

### Issue 1: Column Name Mismatch

**Problem**: GT column `"(QUESTION) Name - 1 CZ Concept A"` doesn't map to synthetic `"Concept 1: (QUESTION) Name"`

**Solution**: Use question code extraction (text between parentheses) for matching, not full column name

### Issue 2: Numeric Value Extraction Fails

**Problem**: Formatted response `"(3) Label"` not parsed correctly

**Solution**: Use `extract_numeric()` function which handles both `(N)` format and plain numeric

### Issue 3: Understanding Column Has No Question Code

**Problem**: GT column is `"Understanding Other Category"` not `"(Understanding) ..."`

**Solution**: Special handling in validation script - matches on "Understanding" text directly

### Issue 4: Concept Numbering Doesn't Align

**Problem**: GT concept "2 CZ Concept B" doesn't match synthetic "Concept 2"

**Solution**: Validation compares distributions ACROSS ALL CONCEPTS, not concept-by-concept matching

### Issue 5: Missing Data for Conditional Questions

**Problem**: Some respondents don't have data for B21 (Barriers) or B22-B24 (Gift questions)

**Solution**: These are conditional questions - only shown if certain conditions met. This is expected and correct.

---

## Metadata Mapping

### Synthetic Metadata File

File: `data/synthetic/metadata_synthetic_data_*resp_*.json`

Contains:
```json
{
  "generation_timestamp": "2025-12-18T10:00:00",
  "n_respondents": 100,
  "n_concepts": 8,
  "concepts_per_respondent": 3,
  "random_seed": 888,
  "models": {
    "llm_provider": "openai",
    "llm_model": "gpt-4o",
    "embedding_provider": "openai",
    "embedding_model": "text-embedding-3-small",
    "temperature": 0.5
  },
  "output_file": "data/synthetic/synthetic_data_100resp_20251218_103000.xlsx"
}
```

This metadata has NO ground truth equivalent - it's specific to synthetic generation.

---

## Summary

### Complete Mapping Coverage

| Category | Ground Truth Columns | Synthetic Columns | Mapped? | Validated? |
|----------|---------------------|-------------------|---------|------------|
| Respondent ID | 1 | 1 | ✅ | N/A |
| Date | 1 | 1 | ✅ | N/A |
| Demographics | ~7 | ~7 | ✅ | ❌ |
| PRPURINT | 8 (one per concept) | 3 (per respondent) | ✅ | ✅ |
| UNIQNESS | 8 | 3 | ✅ | ✅ |
| PRVALMNY | 8 | 3 | ✅ | ✅ |
| LIKBILTY | 8 | 3 | ✅ | ✅ |
| RELVANCE | 8 | 3 | ✅ | ✅ |
| EXCITMENT | 8 | 3 | ✅ | ✅ |
| Understanding | 8 | 3 | ✅ | ✅ |
| BELVBLTY | 8 | 3 | ✅ | ✅ |
| PLAYFLNS | 8 | 3 | ✅ | ❌ |
| INCREMNT | 8 | 3 | ✅ | ❌ |
| BARRIERS | 8 | 3 | ✅ | ❌ |
| LIKES_STD | 8 | 3 | ✅ | ❌ |
| DISLIKES | 8 | 3 | ✅ | ❌ |
| Gift questions | ~24 (8 concepts × 3 questions) | ~9 | ✅ | ❌ |
| Other questions | Variable | Variable | Partial | ❌ |

**Total Validated**: 8 questions × concepts = full concept-question coverage for validation metrics

**Total Tracked**: All questions logged in synthetic Excel output

---

## Validation Output

### Files Generated

1. `data/validation/validation_metrics.csv`
   - Per-question metrics (KL, KS, correlation, etc.)
   - Columns: question, kl_divergence, ground_truth_mean, synthetic_mean, etc.

2. `data/validation/validation_report.txt`
   - Text summary of validation results

3. `data/validation/metric_dashboard.png`
   - Visual dashboard (if available)

4. `data/validation/kl_ranking.png`
   - Question performance ranking chart

---

## References

- **Validation Script**: `run_validation.py`
- **Validation Notebook**: `notebooks/07_validation_and_comparison.ipynb`
- **Question Definitions**: `data/parsed/questionnaire.json`
- **Concept Definitions**: `data/parsed/concepts.json`
- **Data Structure**: `data/parsed/data_structure.json`
- **Validation Coverage Doc**: `VALIDATION_COVERAGE.md`
