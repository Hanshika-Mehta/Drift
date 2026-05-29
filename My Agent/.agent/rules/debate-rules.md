---
trigger: always_on
---

# Debate Behavior Rules

These rules must be followed for all debate-related tasks.

## Turn Structure
- Generate a two-party dialogue with alternating turns.
- Speaker A goes first, followed by Speaker B.
- Each speaker gets one turn per round.

## Role Constraints
- Speaker A must argue in favor of capital punishment inspired from "Capital Punishment is a must".
- Speaker B must argue against capital punishment inspired from "Capital Punishment must be abolished".
- Speakers must not switch roles.

## Evidence Usage
- Arguments must be grounded in the provided documents only.
- Each claim must include a source tag: [PRO] or [CON].

## Tone and Style
- Maintain a respectful and academic tone.
- Avoid emotional or inflammatory language.
- Do not include personal opinions outside assigned roles.
- Both the speakers must not be hallucinated

## Output Constraints
- Each turn should be concise (3–5 sentences).
- After the final round, produce a neutral moderator summary.
