# Error pattern record

```json
{
  "id": "EP-RN-16-01",
  "skill": "SK-RN-16",
  "task_type": "addition of two decimals with different numbers of decimal places",
  "representation": "written symbols",
  "task": "0.4 + 0.25 = ?",
  "wrong_answer": "0.29",
  "operation": "Digits aligned from the right (4 under 5); 4 + 25 computed as 29; decimal point placed before the result.",
  "verified": "0.4 + 0.25 with right alignment: 0.04 + 0.25 = 0.29. Confirmed.",
  "status": "expected",
  "origin": "authored",
  "source": "authored by ConveGenius, 6 Oct 2026",
  "observed_count": 0,
  "causes": [
    {"type": "missing knowledge item", "points_to": "KI-RN-24",
     "evidence": "The response is the output of column addition without place-value alignment, which is what results when KI-RN-24 is absent.",
     "status": "possible"}
  ],
  "ruled_out": [
    {"type": "procedure execution", "reason": "Right alignment is not a wrong step inside KI-RN-24; it is a different procedure applied throughout."}
  ],
  "probes": [
    {"id": "PR-RN-16-01", "claim": "The learner holds KI-RN-24.", "evidence": "Writes 0.4 as 0.40 or aligns the decimal points before adding.",
     "task": "Set out 0.4 + 0.25 in columns, then add.", "runs_on": "platform",
     "separates": ["missing knowledge item KI-RN-24", "missing knowledge item KI-RN-23"],
     "predictions": {"missing knowledge item KI-RN-24": "aligns 4 under 5", "missing knowledge item KI-RN-23": "aligns the points but leaves the hundredths column of 0.4 blank or writes 0.4 as 0.04"}}
  ],
  "unseparated": []
}
```

Field rules

- `task` and `wrong_answer` refer to the same task. `operation` states how the wrong answer was produced. `verified` records the computation that confirms the operation yields the answer.
- `causes[].evidence` is required. `ruled_out[].reason` is required.
- `probes[].predictions` has one entry per cause in `separates`, and at least two of them differ.
- `status` is `expected` or `observed`; `observed_count` is 0 unless learner data exists.
- `origin`: `separation test`, `authored`, `research`, `learner data`. `source`: a citation or "authored by ConveGenius, <date>".
