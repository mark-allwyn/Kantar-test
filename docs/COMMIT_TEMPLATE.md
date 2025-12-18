# Commit Message Template for Experiment Changes

## Format

```
fix(scales): <SCALE_NAME> - <brief description>

Approach: <what you changed and why>
Anchors modified: <which reference sets and levels>

Results (N respondents, seed=X, model):
- Correlation: X.X% (Δ +/-X.Xpp)
- Mean KL: X.XXX (Δ +/-X%)
- <Target Scale> KL: X.XXX → X.XXX (Δ +/-X%)
[- Other affected scales if relevant]

Status: [SUCCESS|FAILED|PARTIAL]
Next: <what to try next or lessons learned>
```

## Example: Successful Change

```
fix(scales): UNIQUENESS - tone down extreme language, add category context

Approach: Replaced superlatives ("never", "exceptionally") with moderate
contextual language across all 6 reference sets. Added "for a scratchcard"
framing to ground expectations and reduce LLM uniqueness bias.
Anchors modified: UNIQUENESS anchor_text_sets[0-5], levels 1-5

Results (100 respondents, seed=888, gpt-4o):
- Correlation: 28.3% (Δ +4.7pp)
- Mean KL: 0.92 (Δ -21%)
- UNIQUENESS KL: 0.76 → 0.42 (Δ -45%)

Status: SUCCESS
Next: Apply similar moderate framing to EXCITEMENT and LIKEABILITY scales
```

## Example: Failed Change

```
fix(scales): EXCITEMENT - generic wording

Approach: Removed category-specific language ("for a lottery game") and
replaced with generic excitement framing to improve transferability.
Anchors modified: EXCITEMENT anchor_text_sets[0], level 3

Results (100 respondents, seed=888, gpt-4o):
- Correlation: 18.2% (Δ -5.4pp)
- Mean KL: 1.55 (Δ +34%)
- EXCITEMENT KL: 0.51 → 0.89 (Δ +75%)

Status: FAILED - made things worse
Next: Rollback to baseline. Generic wording reduced semantic clarity.
Category context appears necessary for proper discrimination.
```

## Example: Partial Success

```
fix(scales): LIKEABILITY + EXCITEMENT - combined improvements

Approach: Applied varied vocabulary to LIKEABILITY (sets 0-5) and moderate
framing to EXCITEMENT (sets 0-5) simultaneously.
Anchors modified: LIKEABILITY anchor_text_sets[0-5], EXCITEMENT anchor_text_sets[0-5]

Results (100 respondents, seed=888, gpt-4o):
- Correlation: 31.2% (Δ +7.6pp)
- Mean KL: 0.68 (Δ -42%)
- LIKEABILITY KL: 0.72 → 0.38 (Δ -47%)
- EXCITEMENT KL: 0.51 → 0.48 (Δ -6%)
- UNIQUENESS KL: 0.42 → 0.58 (Δ +38%) ⚠️

Status: PARTIAL - LIKEABILITY improved but UNIQUENESS regressed
Next: Separate LIKEABILITY changes into own branch. Investigate why
UNIQUENESS regressed when it wasn't modified.
```

## Tips

1. **Always include delta (Δ)** - Makes it easy to see if things improved
2. **Use percentage points (pp) for correlation** - Not percentages
3. **Be specific about which sets/levels** - Helps reproduce later
4. **Document failures thoroughly** - Prevents repeating mistakes
5. **Include "Next" section** - Maintains momentum between experiments
6. **Note unexpected effects** - If unmodified scales change, document it

## Quick Reference

**Status values:**
- `SUCCESS` - Correlation improved, no catastrophic regressions
- `FAILED` - Correlation decreased or target scale got worse
- `PARTIAL` - Mixed results, some improvements, some regressions

**Correlation change notation:**
- `Δ +5.4pp` - Improved by 5.4 percentage points
- `Δ -3.2pp` - Decreased by 3.2 percentage points

**KL divergence change notation:**
- `Δ -45%` - Improved (reduced) by 45%
- `Δ +38%` - Regressed (increased) by 38%
- Lower KL = better, so negative Δ = improvement
