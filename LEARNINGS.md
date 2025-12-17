# SSR Synthetic Survey System: Key Learnings

**Project:** Semantic Similarity Rating (SSR) methodology for synthetic survey generation
**Goal:** Achieve >85% correlation attainment vs ground truth (target: match paper's ~90%)
**Current Status:** 61-64% correlation attainment

---

## Core Methodology Insights

### 1. SSR is Extremely Sensitive to Anchor Wording

**Finding:** The Semantic Similarity Rating (SSR) methodology is highly precise - small wording changes in anchor statements create massive distribution shifts.

**Evidence:**
- Changing EXCITMENT level 3 from "pretty standard for a lottery game" to "fairly routine and familiar" caused KL divergence to explode from 0.75 → 10.80 (14.4x worse)
- RELVANCE anchor rewording caused KL divergence from 0.41 → 7.52 (18.3x worse)
- These are semantically similar phrases but created catastrophic failures

**Implication:** Anchor tuning must be surgical and minimal. Heavy rewrites are counterproductive.

---

### 2. Reverse Polarity Scales Require Special Handling

**Finding:** Some scales have reversed polarity where Level 1 = most positive (e.g., "Very relevant") rather than most negative. These need explicit `is_reversed_polarity=True` flag.

**Evidence:**
- UNIQUENESS scale: 1="Extremely new" (positive) vs 5="Not at all new" (negative)
- RELVANCE scale: 1="Very relevant" (positive) vs 5="Very irrelevant" (negative)
- Without the flag, RELVANCE had KL=5.051; with the flag, KL=0.41 (91.8% improvement)

**Implementation:**
```python
registry.register_scale(Scale(
    id="likert5_relevance_v1",
    is_reversed_polarity=True,  # Critical for correct mapping
    level_labels=[
        "Very relevant",      # Level 1 - most positive
        "Somewhat relevant",
        "Neither relevant nor irrelevant",
        "Somewhat irrelevant",
        "Very irrelevant"     # Level 5 - most negative
    ]
))
```

**Implication:** Always verify ground truth polarity before implementing scales.

---

### 3. Targeted Changes Can Work, But Rarely

**Finding:** Small, focused modifications to specific problematic anchors can sometimes improve performance, but most attempts backfire.

**Evidence:**
- **SUCCESS:** PRVALMNY - Adding "Compared to the stated price" improved KL from 0.32 → 0.19 (39% better)
- **FAILURE:** EXCITMENT - Normalizing tepid response made it 14.4x worse
- **FAILURE:** BELVBLTY - Injecting skepticism made it 33% worse
- **FAILURE:** LIKBILTY - Improving distribution made it 7.5x worse

**Success Rate:** 1 out of 5 attempts (20%)

**Implication:** The risk/reward ratio for anchor modifications is poor. Most changes make things worse.

---

### 4. Calibration Post-Processing Makes Things Worse

**Finding:** Training a calibration model to adjust synthetic responses toward ground truth distributions actually decreased correlation.

**Evidence:**
- Before calibration: Correlation 64.9%, Mean KL 0.52
- After calibration: Correlation 28.3%, Mean KL 2.59
- Calibration introduced artificial concentrations at scale boundaries
- Large bias corrections (-1.096 for PRVALMNY, +1.026 for RELVANCE) pushed values to extremes

**Root Cause:**
- Calibration trained on data that already had distribution issues
- Applying learned biases amplified rather than corrected problems
- Created fractional values before rounding, leading to unrealistic distributions

**Implication:** Post-hoc calibration is not viable for this methodology. Must get distributions right at generation time.

---

## LLM Behavior Patterns

### 5. Systematic LLM Biases

**Observed Biases:**
1. **Positivity Bias:** LLM rates concepts more positively than humans
   - LIKBILTY: GT mean=3.71, Syn mean=4.17 (too positive)

2. **Enthusiasm Bias:** LLM finds things more exciting than humans
   - EXCITMENT: GT mean=2.59, Syn mean=1.50 (too enthusiastic, lower number = more exciting)

3. **Credulity Bias:** LLM is more trusting/believing than humans
   - BELVBLTY: GT mean=3.03, Syn mean=2.15 (too credulous, lower number = more believing)

4. **Value Optimism:** LLM sees better value for money than humans
   - PRVALMNY: GT mean=3.54, Syn mean=2.77 (sees too much value, lower number = better value)

**Pattern:** The LLM (gpt-4o-mini at temperature=0.5) is systematically more optimistic, enthusiastic, and trusting than real survey respondents.

**Implication:** May need to inject realism, skepticism, and tepid responses into anchor statements.

---

### 6. Scale Boundary Avoidance

**Finding:** LLM tends to avoid extreme values (level 1 and level N) compared to humans.

**Evidence:**
- LIKEABILITY: GT has responses at level 1, Syn had 0% at level 1 (before label fix)
- Even after fixes, LLM shows reluctance to choose extreme positions

**Implication:** May need to strengthen extreme anchors or adjust rating logic to not penalize boundary selections.

---

## Performance Benchmarks

### 7. Current Performance vs Targets

| Metric | Current | Target | Gap |
|--------|---------|--------|-----|
| Correlation Attainment | 61-64% | >85% | -23-25 pp |
| Mean KL Divergence | 0.36 | <0.10 | +0.26 |
| KS Similarity | 0.70 | >0.85 | -0.15 |

**Best Questions:**
- UNIQNESS: KL=0.036 (excellent) - after polarity fix
- PRPURINT: KL=0.127 (good)
- LIKBILTY: KL=0.232 (acceptable)

**Problem Questions:**
- EXCITMENT: KL=0.75 (needs improvement)
- BELVBLTY: KL=0.63 (needs improvement)
- RELVANCE: KL=0.41 (needs improvement after polarity fix)
- PRVALMNY: KL=0.32 (needs improvement)

**Paper Benchmarks:**
- GPT-4o with SSR: 0.88 KS similarity (~90% correlation)
- Gemini-2f with SSR: 0.80 KS similarity
- Human test-retest reliability: 0.85 correlation

**Implication:** Current approach is significantly below paper benchmarks. May need fundamentally different strategy.

---

## What Doesn't Work

### 8. Failed Approaches

1. **Heavy Anchor Rewrites:** Catastrophic failures (8.4x worse overall)
2. **Post-hoc Calibration:** Made correlation drop from 64.9% → 28.3%
3. **Injecting Human-like Biases:** Skepticism/tepid anchors broke distributions
4. **Softening Extreme Levels:** Didn't improve boundary avoidance

---

## What Does Work

### 9. Successful Interventions

1. **Fixing Polarity Bugs:** RELVANCE polarity fix gave 91.8% improvement
2. **Minimal Targeted Context:** PRVALMNY "compared to stated price" gave 39% improvement
3. **Proper Scale Design:** Clean, unambiguous level labels and anchors

---

## Open Questions

### 10. Areas Requiring Further Investigation

1. **Model Selection:** Would GPT-4o (vs gpt-4o-mini) close the gap?
2. **Temperature Tuning:** Is 0.5 optimal, or should we try lower/higher?
3. **Embedding Model:** Would a different embedding model improve similarity matching?
4. **Persona Quality:** Are our synthetic personas realistic enough?
5. **Sample Size:** Do we need more respondents for stable metrics?
6. **Ground Truth Quality:** Are there issues with the ground truth data itself?
7. **Context Length:** Are personas getting enough context about concepts?

---

## Recommendations

### 11. Next Steps

**Short Term:**
1. Establish stable baseline metrics with 50+ respondents
2. Accept 61-64% as practical limit for current methodology
3. Document current state for stakeholders

**Medium Term (If Pursuing Higher Accuracy):**
1. Try GPT-4o (stronger model) instead of gpt-4o-mini
2. Experiment with temperature range (0.3-0.7)
3. Try different embedding models
4. Consider ensemble approaches (multiple models/temperatures)

**Long Term:**
1. Investigate hybrid approaches (SSR + traditional scaling)
2. Collect more ground truth data for better calibration
3. Research alternative synthetic generation methodologies

---

## Methodology Notes

### 12. Validation Approach

**Dataset Sizes:**
- Ground Truth: 400 respondents, 8,400 responses (7 questions)
- Synthetic Tests: 16-50 respondents, 480-1,500 responses
- Multiple seeds used for stability testing

**Metrics Used:**
- **KL Divergence:** Primary metric for distribution similarity (lower = better)
- **Correlation:** Pearson correlation of mean scores (target: >0.85)
- **KS Statistic:** Kolmogorov-Smirnov test for distribution match
- **Mean Absolute Error:** Difference in mean scores

---

## Critical Finding: Baseline Performance Instability

### 13. Dramatic Performance Variance Across Seeds

**Finding:** Performance varies DRAMATICALLY across different random seeds and sample sizes.

**Evidence:**
- **Test 1 (20 resp, seed=999, WITH anchor rewrites):** Correlation 61.4%, Mean KL 0.36
- **Test 2 (19 resp, seed=888, WITH anchor rewrites):** Correlation 56.4%, Mean KL 3.02
- **Test 3 (24 resp, seed=999, NO anchor changes):** Correlation 11.1%, Mean KL 1.09

**Key Questions Changes:**
- LIKBILTY: Ranged from 0.23 → 4.32 across tests (18.8x variation!)
- UNIQNESS: Ranged from 0.03 → 0.72 across tests (24x variation!)
- EXCITMENT: Ranged from 0.75 → 10.80 across tests (14x variation!)

**Implication:**
- Small sample sizes (20-30 respondents) produce highly unstable metrics
- Cannot reliably assess interventions with <50 respondents
- Need much larger samples for meaningful comparisons
- The "61-64% baseline" was an artifact of lucky seed + anchor improvements

**Updated Assessment:**
- **True baseline (no modifications):** ~11% correlation attainment
- **With PRVALMNY improvements:** ~56-61% correlation attainment (depending on seed)
- **Gap to target (>85%):** 24-74 percentage points (depending on baseline)

## Version History

- **2025-12-17 11:00:** Initial learnings document created
- **2025-12-17 12:05:** Added critical finding about performance instability
- **Baseline Version:** TRUE baseline (no modifications) shows 11% correlation
- **Failed Experiment:** Extensive anchor rewrites (correlation dropped to 56.4% from lucky 61.4%)

---

## Key Takeaways

1. SSR methodology is extremely sensitive - treat it like precision instrumentation
2. Small wording changes = massive distribution shifts
3. Most interventions make things worse, not better
4. Current performance (61-64%) is significantly below paper benchmarks (90%)
5. May have hit practical limits of gpt-4o-mini for this task
6. Post-hoc calibration doesn't work - must get it right at generation time
7. Polarity bugs can cause 18x worse performance - always verify ground truth assumptions
