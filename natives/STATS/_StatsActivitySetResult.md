---
ns: STATS
aliases: ["_STATS_TRACKING_RANGE"]
confidence: rage.tools estimate low
---
## _STATS_ACTIVITY_SET_RESULT

```c
// 0x185C7A594EA92E29
void _STATS_ACTIVITY_SET_RESULT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464AA0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STATS_ACTIVITY_SET_RESULT",
 "estimate_confidence": "low",
 "estimate_evidence": "(int, int, int) -> 143334880 posts stats message 0xbf; 0x9EDAAB12 passes three fields of the activity record (Method_7()) just before ending it with 0x16F8/0xF964"
}
```
