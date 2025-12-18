# Experiment Tracking Workflow

## Overview
This workflow enables fast iteration on SSR anchor text changes with full tracking and easy rollback. **Main branch is never touched** - all work happens on experiment branches.

## Quick Start

```bash
# 1. Start new experiment from baseline
git checkout experiment/baseline-2025-12-18
git checkout -b experiment/<your-experiment-name>

# 2. Make anchor changes
vim src/scales/registry.py

# 3. Test
python run_full_pipeline.py -n 100 --seed 888 --model gpt-4o
python run_validation.py

# 4. Tag if successful
./scripts/tag_experiment.sh SUCCESS  # Auto-tags from validation results

# 5. Compare to baseline
git diff baseline-current-state HEAD src/scales/registry.py
```

## Branch Naming Convention

```
experiment/<scale>-<approach>-v<version>
```

**Examples:**
- `experiment/uniqueness-contextual-v1`
- `experiment/likeability-varied-vocab-v2`
- `experiment/excitement-grounded-v1`
- `experiment/multi-scale-combined-v1`

## Tag Naming Convention

```
exp-<scale>-<result>-<correlation>pct
```

**Examples:**
- `exp-uniq-SUCCESS-26.5pct` (successful experiment)
- `exp-like-FAILED-18.2pct` (failed experiment)
- `baseline-current-state` (baseline tag)

## Detailed Workflow

### Creating a New Experiment

```bash
# Always start from baseline or best performer
git checkout experiment/baseline-2025-12-18

# Create experiment branch
git checkout -b experiment/uniqueness-contextual-v2

# Document your hypothesis (optional but recommended)
echo "## Hypothesis
Toning down extreme language in UNIQUENESS anchors will reduce
LLM's tendency to rate concepts as overly unique.

## Approach
Replace superlatives (\"never\", \"exceptionally\") with moderate
contextual language. Add \"for a scratchcard\" framing.

## Prediction
UNIQUENESS KL: 0.76 → 0.40 (-47%)
Overall correlation: 23.6% → 28.0% (+4.4pp)
" > experiment_notes.md
```

### Making Changes

```bash
# Edit anchor texts in src/scales/registry.py
vim src/scales/registry.py

# Modify specific reference sets (NOT default anchor_texts)
# Example: UNIQUENESS anchor_text_sets[0-5]
```

###Running the Test

```bash
# Standard test configuration
python run_full_pipeline.py \
  -n 100 \
  --seed 888 \
  --model gpt-4o \
  --parallel 5

# With larger embedding model
python run_full_pipeline.py \
  -n 100 \
  --seed 888 \
  --model gpt-4o \
  --embedding-model text-embedding-3-large \
  --parallel 5

# Run validation
python run_validation.py
```

### Evaluating Results

Check the validation report:
```bash
cat data/validation/validation_report.txt
```

**Key metrics to check:**
- **Mean KS Similarity** - Target: >0.85 (paper benchmark)
- **Correlation Attainment** - Target: >85%
- **Mean KL Divergence** - Lower is better (<0.10 = excellent)
- **Per-scale KL** - Identify which scales improved/regressed

**Success criteria:**
- Overall correlation improved vs. baseline
- No catastrophic regression on any scale (KL increase >50%)
- Target scale(s) show meaningful improvement

### Committing Results

**If SUCCESS:**
```bash
git add src/scales/registry.py
git commit -m "fix(scales): UNIQUENESS - contextual framing

Approach: Replaced superlatives with moderate contextual language.
Added \"for a scratchcard\" framing to ground expectations.
Anchors modified: UNIQUENESS sets 0-5, levels 1-5

Results (100 respondents, seed=888, gpt-4o):
- Correlation: 28.3% (Δ +4.7pp from baseline)
- Mean KL: 0.92 (Δ -21%)
- UNIQUENESS KL: 0.76 → 0.42 (Δ -45%)

Status: SUCCESS
Next: Apply similar approach to EXCITEMENT scale"

# Tag with performance
git tag exp-uniq-contextual-28.3pct
git push origin experiment/uniqueness-contextual-v2 --tags
```

**If FAILED:**
```bash
git add src/scales/registry.py
git commit -m "fix(scales): UNIQUENESS - contextual framing

Approach: Replaced superlatives with moderate contextual language.
Anchors modified: UNIQUENESS sets 0-5, levels 1-5

Results (100 respondents, seed=888, gpt-4o):
- Correlation: 18.2% (Δ -5.4pp from baseline) ❌
- UNIQUENESS KL: 0.76 → 1.24 (+63%) ❌

Status: FAILED - made things worse
Rollback: Revert to baseline approach
Analysis: Generic language may have reduced semantic clarity"

git tag exp-uniq-contextual-FAILED
# Optional: push for documentation
# git push origin experiment/uniqueness-contextual-v2 --tags
```

### Comparing Experiments

```bash
# Compare anchor texts between two experiments
git diff baseline-current-state exp-uniq-contextual-28.3pct \
  src/scales/registry.py

# Using the helper script
./scripts/compare_experiments.sh baseline-current-state exp-uniq-contextual-28.3pct

# View all experiment tags
git tag -l "exp-*" | sort

# View only successful experiments
git tag -l "exp-*-*pct" | grep -v FAILED | sort
```

### Rolling Back

```bash
# Scenario 1: Rollback uncommitted changes
git checkout src/scales/registry.py

# Scenario 2: Rollback to specific experiment
git checkout exp-uniq-contextual-28.3pct src/scales/registry.py

# Scenario 3: Rollback to baseline
git checkout baseline-current-state src/scales/registry.py

# Scenario 4: Switch to different experiment branch
git checkout experiment/uniqueness-contextual-v1
```

### Building on Success

```bash
# If experiment was successful, use it as base for next experiment
git checkout experiment/uniqueness-contextual-v2  # The successful one
git checkout -b experiment/excitement-grounded-v1

# Now build on the improvements
vim src/scales/registry.py  # Add EXCITEMENT improvements
```

## Batch Testing (Overnight/Weekend)

Create a batch script to test multiple configurations:

```bash
#!/bin/bash
# scripts/batch_experiments.sh

EXPERIMENTS=(
  "experiment/uniqueness-v1"
  "experiment/uniqueness-v2"
  "experiment/excitement-v1"
  "experiment/likeability-v1"
)

for exp in "${EXPERIMENTS[@]}"; do
  echo "Testing: $exp"
  git checkout $exp

  python run_full_pipeline.py \
    -n 100 \
    --seed 888 \
    --model gpt-4o \
    --parallel 5

  python run_validation.py

  # Save results
  mkdir -p data/experiments/$exp
  cp data/validation/* data/experiments/$exp/

  echo "Completed: $exp"
  echo "---"
done

# Return to baseline
git checkout experiment/baseline-2025-12-18
```

## Finding Best Configuration

```bash
# List all successful experiments sorted by correlation
git tag -l "exp-*-*pct" | grep -v FAILED | sort -t- -k3 -n

# View commit message for specific experiment
git log exp-uniq-contextual-28.3pct -1 --pretty=format:"%B"

# Check out the best performer
BEST=$(git tag -l "exp-*-*pct" | grep -v FAILED | sort -t- -k3 -nr | head -1)
git checkout $BEST src/scales/registry.py
```

## Troubleshooting

**Q: I made changes but forgot to branch - how do I save them?**
```bash
git stash  # Save changes
git checkout -b experiment/my-forgotten-changes
git stash pop  # Restore changes
```

**Q: How do I see what changed in a specific experiment?**
```bash
git show exp-uniq-contextual-28.3pct:src/scales/registry.py
```

**Q: I want to combine improvements from multiple experiments**
```bash
# Checkout baseline
git checkout experiment/baseline-2025-12-18
git checkout -b experiment/combined-best-v1

# Cherry-pick specific changes (advanced)
git show exp-uniq-28.3pct:src/scales/registry.py > /tmp/uniq.txt
git show exp-like-34.2pct:src/scales/registry.py > /tmp/like.txt
# Manually merge the improvements in src/scales/registry.py
```

**Q: How do I reproduce a past experiment exactly?**
```bash
git checkout <tag-name>
# Note the seed, model, config from commit message
python run_full_pipeline.py -n 100 --seed 888 --model gpt-4o
```

## Best Practices

1. **Always use structured commit messages** - Future you will thank you
2. **Tag every experiment** - Even failures provide learning
3. **Document hypotheses** - Helps avoid repeating failed approaches
4. **Compare frequently** - Use git diff to understand what changed
5. **Start from baseline** - Unless building on a successful experiment
6. **Test one scale at a time** - Easier to identify cause/effect
7. **Keep experiment notes** - Create experiment_notes.md in each branch
8. **Don't delete failed branches** - They're valuable documentation

## Next Steps

After setting up this workflow:
1. Create your first experiment branch
2. Make a small test change
3. Run the pipeline
4. Practice committing and tagging
5. Practice comparing and rolling back
6. Iterate to close the 63.7pp gap to 85% target!
