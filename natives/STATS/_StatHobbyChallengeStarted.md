---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_HOBBY_CHALLENGE_STARTED

```c
// 0x2D863BDBD9D067A5
void _STAT_HOBBY_CHALLENGE_STARTED(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04463AB0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_HOBBY_CHALLENGE_STARTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (activity hash, challenge hash) -> 143334050 posts message 0xcd; callers pass (func_2562CA(activity), func_4228A6(challenge)), keysbossradarstation (0, 0xF1E57A28)"
}
```
