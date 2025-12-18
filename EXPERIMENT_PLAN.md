# SSR Optimization Experiment Plan

**Goal**: Close the 61.6pp gap from 23.4% to 85% correlation attainment

**Baseline Performance** (experiment/baseline-2025-12-18, tag: exp-baseline-23.4pct):
- Correlation Attainment: 23.4%
- Mean KL Divergence: 0.428
- Mean KS Similarity: 0.666

## Problem Scale Rankings (Worst to Best)

1. **UNIQNESS** - KL: 1.119 (CRITICAL - 2.5x worse than target)
2. **BELVBLTY** - KL: 0.512
3. **LIKBILTY** - KL: 0.500
4. **EXCITMENT** - KL: 0.398
5. **RELVANCE** - KL: 0.236
6. **PRVALMNY** - KL: 0.188
7. **PRPURINT** - KL: 0.045 (EXCELLENT - keep as-is)

---

## Phase 1: Critical Fixes (Target: +15-20pp)

Focus on worst performing scale with highest impact potential.

### Experiment 1.1: UNIQNESS - Baseline Analysis
- **Status**: [x] COMPLETE (2025-12-18)
- **Branch**: experiment/baseline-2025-12-18 (baseline validation)
- **Goal**: Understand why UNIQNESS has catastrophic KL=1.119
- **Findings**:
  - LLM is systematically UNDER-RATING uniqueness
  - Ground Truth Mean: 3.64 (moderately unique)
  - Synthetic Mean: 2.45 (not very unique)
  - Gap: -1.19 points (33% lower than should be)
  - Root Cause: Current "moderate contextual language" makes concepts seem TOO unique, so LLM rates them lower
- **Hypothesis**: Need to make anchors LESS distinctive so LLM rates concepts as MORE unique

### Experiment 1.2: UNIQNESS - Conservative Adjustment
- **Status**: [ ] Not Started
- **Branch**: experiment/uniqueness-conservative-v1
- **Depends On**: 1.1
- **Goal**: Reduce UNIQNESS KL from 1.119 to <0.50
- **Approach**:
  - If LLM under-rates: Make anchors MORE distinctive/extreme
  - If LLM over-rates: Tone down superlatives further
  - Adjust only 1-2 reference sets first to test impact
- **Expected Impact**: +5-8pp correlation
- **Success Criteria**: UNIQNESS KL < 0.50, no regression on PRPURINT

### Experiment 1.3: UNIQNESS - Full Optimization
- **Status**: [ ] Not Started
- **Branch**: experiment/uniqueness-optimized-v1
- **Depends On**: 1.2 (if successful)
- **Goal**: Reduce UNIQNESS KL from ~0.50 to <0.20
- **Approach**: Apply successful adjustments from 1.2 to all 6 reference sets
- **Expected Impact**: +3-5pp correlation
- **Success Criteria**: UNIQNESS KL < 0.20, correlation >32%

### Experiment 1.4: BELVBLTY - Targeted Fix
- **Status**: [ ] Not Started
- **Branch**: experiment/believability-v1
- **Depends On**: 1.3 (if successful)
- **Goal**: Reduce BELVBLTY KL from 0.512 to <0.30
- **Approach**:
  - Apply lessons learned from UNIQNESS
  - Focus on credibility/plausibility language
  - Test with 2-3 reference sets before full rollout
- **Expected Impact**: +3-5pp correlation
- **Success Criteria**: BELVBLTY KL < 0.30, correlation >36%

---

## Phase 2: Medium Priority Fixes (Target: +10-15pp)

### Experiment 2.1: LIKBILTY - Ground Truth Language Matching
- **Status**: [X] FAILED (2025-12-18)
- **Branch**: experiment/likeability-v1
- **Goal**: Reduce LIKBILTY KL from 0.583 to <0.30
- **Problem Analysis**:
  - LLM rates concepts as MORE LIKEABLE than humans (Syn mean=2.98 vs GT mean=3.71)
  - Gap of -0.73 points means LLM is too positive
  - GT uses specific language: "quite a bit", "somewhat" for nuanced levels
  - Current anchors may be too extreme, making mediocre concepts seem relatively good
- **Approach**:
  - Match ground truth vocabulary exactly: "like very much", "quite a bit", "somewhat"
  - Ensure clear semantic distance in embedding space between positive/negative anchors
  - Keep 6 reference sets but align all to GT terminology
  - Test with 30 respondents first for rapid iteration
- **Results** (100 respondents, n=74 valid):
  - LIKBILTY KL: 0.4564 (22% improvement from 0.583, but still far from target <0.30)
  - Mean gap: GT=3.71, Syn=2.64 (1.07 points - LLM still too positive)
  - Correlation Attainment: 39.1% (DOWN 18pp from 21.7% baseline)
  - Mean KL Divergence: 0.4407 (worse than baseline)
  - UNINTENDED SIDE EFFECTS: BELVBLTY regressed to 0.5761, UNIQNESS to 1.2810
- **Root Cause**: GT vocabulary matching for LIKBILTY created embedding space shifts that damaged other scales
- **Conclusion**: FAILED - Rollback required. Cannot optimize one scale at expense of others
- **Learning**: Scale-specific vocabulary changes risk breaking global calibration

### Experiment 2.2: EXCITMENT - Arousal Calibration
- **Status**: [ ] Not Started
- **Branch**: experiment/excitement-arousal-v1
- **Goal**: Reduce EXCITMENT KL from 0.398 to <0.20
- **Approach**:
  - Test if arousal/energy levels in anchors match ground truth
  - Adjust intensity of excitement descriptors
- **Expected Impact**: +2-4pp correlation
- **Success Criteria**: EXCITMENT KL < 0.20, correlation >43%

### Experiment 2.3: Multi-Scale Interaction Test
- **Status**: [ ] Not Started
- **Branch**: experiment/multi-scale-interaction-v1
- **Goal**: Test if fixing multiple scales simultaneously creates synergy
- **Approach**:
  - Combine best UNIQNESS + BELVBLTY + LIKBILTY fixes
  - Test for unexpected interactions
- **Expected Impact**: +5-10pp correlation (if synergistic)
- **Success Criteria**: Correlation >48%, all three scales KL <0.25

---

## Phase 3: Fine-Tuning (Target: +10-15pp)

### Experiment 3.1: RELVANCE - Contextual Grounding
- **Status**: [ ] Not Started
- **Branch**: experiment/relevance-context-v1
- **Goal**: Reduce RELVANCE KL from 0.236 to <0.15
- **Approach**: Strengthen category-specific relevance framing
- **Expected Impact**: +2-3pp correlation
- **Success Criteria**: RELVANCE KL < 0.15

### Experiment 3.2: PRVALMNY - Value Optimization
- **Status**: [ ] Not Started
- **Branch**: experiment/value-money-v1
- **Goal**: Reduce PRVALMNY KL from 0.188 to <0.10
- **Approach**: Refine value-for-money trade-off language
- **Expected Impact**: +1-3pp correlation
- **Success Criteria**: PRVALMNY KL < 0.10

### Experiment 3.3: Global Anchor Refinement
- **Status**: [ ] Not Started
- **Branch**: experiment/global-refinement-v1
- **Goal**: Apply systematic improvements across all scales
- **Approach**:
  - Test different reference set strategies
  - Evaluate if some reference sets perform better than others
  - Consider reducing from 6 to 3-4 reference sets
- **Expected Impact**: +5-8pp correlation
- **Success Criteria**: Correlation >63%

---

## Phase 4: Advanced Techniques (Target: +10-20pp)

### Experiment 4.1: Embedding Model Comparison
- **Status**: [ ] Not Started
- **Branch**: experiment/embedding-comparison-v1
- **Goal**: Test if different embedding models improve SSR matching
- **Approach**:
  - Compare text-embedding-3-small vs text-embedding-3-large
  - Test Gemini embeddings (text-embedding-004)
  - Measure impact on KL divergence
- **Expected Impact**: +3-8pp correlation
- **Success Criteria**: Find embedding model with >5pp improvement

### Experiment 4.2: Reference Set Optimization
- **Status**: [ ] Not Started
- **Branch**: experiment/reference-set-optimization-v1
- **Goal**: Find optimal number and selection of reference sets
- **Approach**:
  - Test 3, 4, 5, 6 reference sets
  - Test different selection strategies
  - Evaluate computation vs accuracy trade-off
- **Expected Impact**: +2-5pp correlation
- **Success Criteria**: Correlation >70%

### Experiment 4.3: LLM Model Comparison
- **Status**: [ ] Not Started
- **Branch**: experiment/llm-comparison-v1
- **Goal**: Test if different LLMs produce better persona variation
- **Approach**:
  - Compare GPT-4o vs GPT-4o-mini
  - Test Gemini 2.0 Flash (if available)
  - Measure persona diversity and rating consistency
- **Expected Impact**: +3-7pp correlation
- **Success Criteria**: Find LLM with >5pp improvement

### Experiment 4.4: Hybrid Approach
- **Status**: [ ] Not Started
- **Branch**: experiment/hybrid-approach-v1
- **Goal**: Combine best techniques from all phases
- **Approach**:
  - Best anchor texts from Phase 1-3
  - Best embedding model from 4.1
  - Best reference set strategy from 4.2
  - Best LLM from 4.3
- **Expected Impact**: +5-15pp correlation
- **Success Criteria**: Correlation ≥85% (TARGET ACHIEVED)

---

## Contingency Experiments

### Contingency A: Calibration Testing
- **Status**: [ ] Not Started
- **Trigger**: If Phase 1-2 shows <15pp improvement
- **Goal**: Test if calibration/temperature adjustments help
- **Approach**: Systematic temperature sweep for SSR rating (0.7-1.3)

### Contingency B: Ground Truth Analysis
- **Status**: [ ] Not Started
- **Trigger**: If specific scales remain >0.50 KL after targeted fixes
- **Goal**: Deep dive into ground truth distribution anomalies
- **Approach**: Statistical analysis of ground truth for outliers/biases

### Contingency C: Anchor Text A/B Testing
- **Status**: [ ] Not Started
- **Trigger**: If improvements plateau before 85%
- **Goal**: Systematic A/B testing of anchor variations
- **Approach**: Generate 3-5 variations per scale, test all combinations

---

## Success Metrics

**Target Performance** (85% correlation attainment):
- Correlation Attainment: ≥85%
- Mean KL Divergence: <0.10
- Mean KS Similarity: >0.85
- All scales KL: <0.20

**Minimum Viable Performance** (70% correlation attainment):
- Correlation Attainment: ≥70%
- Mean KL Divergence: <0.20
- Mean KS Similarity: >0.75
- Critical scales (UNIQNESS, BELVBLTY, LIKBILTY) KL: <0.30

---

## Experiment Execution Guidelines

1. **Always branch from baseline** unless building on a successful experiment
2. **Test with 100 respondents** for speed (200 for final validation)
3. **Use seed=888** for reproducibility
4. **One scale at a time** in Phases 1-2 (easier to debug)
5. **Mark experiments as SUCCESS/FAILED/PARTIAL** in commit messages
6. **Tag every experiment** with correlation percentage
7. **Document unexpected findings** in commit messages
8. **Compare to baseline** after every experiment
9. **If regression occurs**, immediately rollback and analyze
10. **Celebrate wins** - every percentage point matters!

---

## Quick Commands Reference

```bash
# Start new experiment
git checkout experiment/baseline-2025-12-18
git checkout -b experiment/<name>

# Test
python run_full_pipeline.py -n 100 --seed 888 --model gpt-4o --parallel 5

# Validate
python run_validation.py

# Commit if successful
git add src/scales/registry.py
git commit  # Use template from docs/COMMIT_TEMPLATE.md
git tag exp-<name>-XX.Xpct

# Compare to baseline
./scripts/compare_experiments.sh baseline-current-state HEAD

# Rollback if failed
git checkout src/scales/registry.py
```

---

## Progress Tracking

**Last Updated**: 2025-12-18 13:13
**Current Baseline**: exp-baseline-23.4pct
**Current Best**: exp-baseline-23.4pct (same as baseline)
**Gap to Target**: 61.6pp
**Experiments Completed**: 0
**Experiments In Progress**: 0
