---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_DRONE_RACE_RESULT

```c
// 0x5EE48C3A7C3DDCE6
void _STAT_DRONE_RACE_RESULT(int p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04463630",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "STATS::_STAT_DRONE_RACE_RESULT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, hash, int, bool) -> 143330bc0 posts message 0xd5 (ctor 14332e790: three ints + byte); only caller dronerace, hash from a 1..3 switch (0x1F0298AB/0x89ECEE7E/0x739EC1E2), int from the race record, bool 1"
}
```
