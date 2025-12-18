#!/bin/bash
# Compare two experiments - shows anchor text differences

if [ $# -ne 2 ]; then
    echo "Usage: ./scripts/compare_experiments.sh <tag1|branch1> <tag2|branch2>"
    echo ""
    echo "Examples:"
    echo "  ./scripts/compare_experiments.sh baseline-current-state exp-uniq-28.3pct"
    echo "  ./scripts/compare_experiments.sh experiment/baseline-2025-12-18 experiment/uniqueness-v2"
    echo ""
    echo "Available tags:"
    git tag -l "exp-*" | head -10
    exit 1
fi

REF1=$1
REF2=$2

echo "================================================================================"
echo "EXPERIMENT COMPARISON"
echo "================================================================================"
echo ""
echo "Comparing: $REF1 → $REF2"
echo ""

# Check if refs exist
if ! git rev-parse --verify "$REF1" > /dev/null 2>&1; then
    echo "Error: '$REF1' not found"
    exit 1
fi

if ! git rev-parse --verify "$REF2" > /dev/null 2>&1; then
    echo "Error: '$REF2' not found"
    exit 1
fi

# Show commit messages
echo "-------------------------------------------------------------------------------"
echo "EXPERIMENT 1: $REF1"
echo "-------------------------------------------------------------------------------"
git log $REF1 -1 --pretty=format:"%B" 2>/dev/null || echo "(No commit message)"
echo ""
echo ""

echo "-------------------------------------------------------------------------------"
echo "EXPERIMENT 2: $REF2"
echo "-------------------------------------------------------------------------------"
git log $REF2 -1 --pretty=format:"%B" 2>/dev/null || echo "(No commit message)"
echo ""
echo ""

# Show diff in anchor texts
echo "-------------------------------------------------------------------------------"
echo "ANCHOR TEXT CHANGES (src/scales/registry.py)"
echo "-------------------------------------------------------------------------------"
echo ""

git diff $REF1..$REF2 src/scales/registry.py

# Summary
echo ""
echo "================================================================================"
echo "SUMMARY"
echo "================================================================================"
echo ""
echo "To apply changes from $REF2:"
echo "  git checkout $REF2 src/scales/registry.py"
echo ""
echo "To see full diff with context:"
echo "  git diff $REF1..$REF2 src/scales/registry.py | less"
echo ""
echo "To checkout this experiment:"
echo "  git checkout $REF2"
echo ""
