---
ns: STATS
confidence: rage.tools estimate low
---
## _APPLY_RELATIONSHIP_CHANGE

```c
// 0x47843B2F01E68D8C
void _APPLY_RELATIONSHIP_CHANGE(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FC120",
 "calls": 180,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_APPLY_RELATIONSHIP_CHANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash): player manager DAT_14a94b7a8 (+0x140 map) entry for the first hash, stat 0xAB1347A3 Relationship / 0x21C828AF Disable checks, adds the entry's deltas to Relationship stats for both characters; sorts after ADD_PROP_SET_FOR_VEHICLE; no new evidence"
}
```
