---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_HOBBY_CHALLENGE_PROGRESS

```c
// 0xE5DA754A18F1D809
void _STAT_HOBBY_CHALLENGE_PROGRESS(unsigned int p0, int p1, int p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04463A50",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "STATS::_STAT_HOBBY_CHALLENGE_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (activity hash, challenge hash, int, bool) -> 143334160 posts message 0xce; callers pass func_2562CA(activity), func_4228A6(challenge), count+1 and a flag; also keysbossradarstation"
}
```
