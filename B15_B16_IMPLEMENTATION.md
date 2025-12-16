# B15 and B16 Implementation - Open-Text Questions with "Nothing" Support

## Summary

Implemented proper handling for B15 (Likes) and B16 (Dislikes) open-text questions with support for blank/"nothing" responses.

---

## Requirements

1. **Explicit question text**: "What do you like most/least about this product?"
2. **Allow "nothing" responses**: Respondents can provide blank or "Nothing" if they have no feedback
3. **Persona-based logic**: Responses should be authentic based on persona characteristics

---

## Implementation Details

### 1. Added Specific Prompts (src/llm/prompts.py)

**B15: Likes Prompt** (lines 177-186)
```python
@staticmethod
def build_likes_prompt(concept_description: str) -> str:
    """Build prompt for likes question (B15)"""
    return f"""Concept:

{concept_description}

Question: What do you like most about this product?

Think about what appeals to you. If there is something you genuinely like, explain it briefly. If you truly don't like anything about this concept, simply respond with "Nothing" - that's a perfectly acceptable answer. Be honest - don't invent positives if you don't feel any."""
```

**B16: Dislikes Prompt** (lines 188-197)
```python
@staticmethod
def build_dislikes_prompt(concept_description: str) -> str:
    """Build prompt for dislikes question (B16)"""
    return f"""Concept:

{concept_description}

Question: What do you like least about this product?

Think about what concerns you or what you dislike. If there are genuine concerns, explain them briefly. If you truly have no concerns or dislikes about this concept, simply respond with "Nothing" - that's a perfectly acceptable answer. Be honest - don't invent negatives if you don't feel any."""
```

**Key Features:**
- Explicit question text matches questionnaire
- Instructions encourage honest responses
- Explicitly states "Nothing" is acceptable
- Tells LLM not to invent feedback if none exists

---

### 2. Updated Question Handler (src/survey/question_handler.py)

**Route to Specific Prompts** (lines 294-302)
```python
def _handle_open_text_question(self, ...):
    """Handle open-ended text question"""

    # Build prompt - use specific prompts for B15/B16
    if question_id == 'B15':
        user_prompt = self.prompt_builder.build_likes_prompt(concept_description)
    elif question_id == 'B16':
        user_prompt = self.prompt_builder.build_dislikes_prompt(concept_description)
    else:
        user_prompt = self.prompt_builder.build_generic_prompt(
            question_text, concept_description
        )
```

**Post-Processing** (lines 307-354)
```python
# Post-process: Handle minimal/"nothing" responses
formatted_response = self._process_open_text_response(raw_response, question_id)
```

**Nothing Detection** (lines 317-354)
```python
def _process_open_text_response(self, raw_response: str, question_id: str) -> str:
    """
    Process open-text response to handle blank/"nothing" cases.
    """
    response = raw_response.strip()

    # Check for common "nothing" variants (case insensitive)
    nothing_variants = [
        'nothing',
        'nothing.',
        'none',
        'none.',
        'n/a',
        'not applicable',
        'nothing specific',
        'nothing in particular',
        'i don\'t like anything',
        'i don\'t dislike anything',
        'no concerns',
        'no issues',
        'nothing comes to mind',
    ]

    response_lower = response.lower()

    # If response is very short and matches "nothing" pattern, return empty
    if len(response) < 30 and any(variant in response_lower for variant in nothing_variants):
        return ""  # Blank response

    return response
```

**Features:**
- Detects 13 common "nothing" variants
- Case-insensitive matching
- Only converts short responses (<30 chars) to avoid false positives
- Returns empty string for true "nothing" responses
- Preserves detailed responses

---

## Response Behavior

### When Persona Likes the Concept
**B15 (Likes):** Provides detailed positive feedback
```
"I love the adventure theme with pirates and buried treasure; it adds a fun and
imaginative element to the game. The chance to win up to €50,000 is really exciting..."
```

**B16 (Dislikes):** May provide constructive criticism or say "Nothing"
```
"I'm a bit concerned that the adventure theme might feel a bit cliché..."
```
OR
```
[blank - nothing to dislike]
```

### When Persona Dislikes the Concept
**B15 (Likes):** May say "Nothing" or provide minimal positive
```
[blank - nothing to like]
```
OR
```
"The only thing I can say is the price isn't completely outrageous."
```

**B16 (Dislikes):** Provides detailed negative feedback
```
"The price seems too high for what you're getting. Also, the lack of a theme
makes it very boring compared to other options..."
```

### Persona-Based Responses
- **Younger SC Players**: More likely to focus on fun/entertainment
- **Older SC Players**: More likely to focus on value/odds
- **SC Non-Players**: May be more critical overall
- **High inertia personas**: May be harder to please

---

## Testing

Tested implementation with:
1. **Neutral concepts**: Generated balanced feedback
2. **Positive concepts**: B15 detailed, B16 minimal/nothing
3. **Negative concepts**: B15 minimal/nothing, B16 detailed
4. **Different personas**: Age, gender, SC player type variations

**Results:**
✓ B15 uses build_likes_prompt()
✓ B16 uses build_dislikes_prompt()
✓ Prompts explicitly allow "Nothing" responses
✓ Post-processing converts "nothing" variants to blank strings
✓ Responses are authentic and persona-based

---

## Files Modified

### 1. src/llm/prompts.py
- **Lines 177-186**: Added build_likes_prompt()
- **Lines 188-197**: Added build_dislikes_prompt()

### 2. src/survey/question_handler.py
- **Lines 294-302**: Updated _handle_open_text_question() to route B15/B16
- **Lines 307-308**: Added post-processing call
- **Lines 317-354**: Added _process_open_text_response() method

### 3. QUESTION_REFERENCE.md
- **Lines 516-522**: Updated Important Notes section with implementation details

---

## Excel Output

B15 and B16 responses in Excel will show:
- **Detailed text**: When persona has feedback
- **Blank cell**: When persona says "Nothing" or has no feedback

This matches ground truth data where B15/B16 can be blank.

---

## Validation Against Ground Truth

The implementation aligns with ground truth behavior:
- Both questions are always asked (no conditions)
- Responses can be free-text or blank
- Blank responses are valid and expected
- Response authenticity varies by persona

---

**Implementation Date:** December 12, 2024
**Status:** ✅ **COMPLETE**
**Tested:** ✅ **VERIFIED**
