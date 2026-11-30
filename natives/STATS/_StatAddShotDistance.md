---
ns: STATS
aliases: ["_STAT_ADD_COLLECTABLE_PROGRESS"]
confidence: rage.tools estimate low
---
## _STAT_ADD_SHOT_DISTANCE

```c
// 0xE5F42E6CF2823D3F
void _STAT_ADD_SHOT_DISTANCE(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044633E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STAT_ADD_SHOT_DISTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts a (int, hash, float) stats message (1433336e0, pool 0x148568a78); script passes \"shot\" or 0x316AA0E2 and a distance between two points; wording guessed"
}
```
