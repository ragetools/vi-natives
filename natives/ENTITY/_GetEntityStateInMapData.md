---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_ENTITY_STATE_IN_MAP_DATA

```c
// 0xE4F7CE1717B715B2
BOOL _GET_ENTITY_STATE_IN_MAP_DATA(unsigned int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04468F90",
 "calls": 105,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_ENTITY_STATE_IN_MAP_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14190fd20(hash, index, struct*) over the hash-keyed container table DAT_14ab76980, filled from the live entity, written back by 0x2E10519A07E5E22B (unnamed, in the STREAMING run at 0x446a160); sorts before GET_ID_OF_THIS_THREAD; the noun map data is still a guess"
}
```
