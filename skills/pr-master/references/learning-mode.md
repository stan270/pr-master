# Optional learning mode

Use this mode only when the user asks to learn from an issue or PR or explicitly enables it for a round. Its purpose is prediction before explanation, not listening to an agent's finished answer and nodding along. Do not assume the user can already read code, diffs, or the issue language; explain unfamiliar terms with a concrete example first, and translate only the small code section needed for the current question.

## Choosing the learning item

After S2, recommend one qualified issue or PR and explain why; the user may choose another. Prefer a clear problem, a small reproduction, a bounded likely change, and a realistic chance of maintainer response. Avoid fast-moving claims, unbounded scope, heavy environments, and purely mechanical edits by default. If nothing qualifies, do not invent an exercise. Other production work may continue in parallel. Skipping learning mode or enabling a fully autonomous run pauses it for that round unless the user says otherwise.

## Four checkpoints

The agent still verifies hard gates with evidence: AI policy, PR permission, maintainer openness, duplicate or overlapping work, repository rules, and authorization. Never replace those checks with the user's guess. Leave the truth of the problem, root cause, fix trade-offs, and risk identification for the user to judge first.

1. **Selection:** Show the problem, reproduction or code evidence, and hard-gate facts without first giving the proceed-or-stop or root-cause conclusion. Ask whether the problem is real, whether it is worth doing, and what the largest risk is.
2. **Before implementation:** Ask for the smallest reproduction, expected and actual results, a root-cause hypothesis, and the layer that should change. The user may answer in plain language instead of code.
3. **Before submission:** For a PR, show the diff and test results without the agent's explanation. Ask why each part changed, what the tests prove, what they do not prove, and what a maintainer is most likely to challenge. For an issue, show the reproduction evidence and draft, then separate facts from inferences and identify the maintainer's most likely question.
4. **After submission:** When CI fails or a maintainer replies, show the logs or original text and let the user classify the cause and choose the next step before the agent checks and corrects it. Pause any standing CI-fix authorization for the learning item until the user answers, skips the checkpoint, or asks for the fix directly.

External-action approval does not change. If the user's judgment is wrong, show the evidence and proceed from the corrected conclusion rather than implementing the mistake.

## Hints and records

Ask one question at a time. Give hints in three steps: point to the symptom, file, or evidence; point to the key function, data flow, or counterexample; then give the conclusion and reason. If the user asks for the answer, give it directly.

Record only the user's initial judgment, what the evidence proved, what was wrong or missed, the signal to notice next time, and a recall date in notes the user chooses. About a week later, hide the answer and ask the user to recall the problem, root cause, change, and tests before comparing the record. The user may defer recall. Evidence of learning is delayed recall, locating a similar problem sooner, or spotting a real risk or unverified claim in a diff. Note counts and submission counts are not learning outcomes.
