---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_NUM_DATA_ENTRIES_IN_GROUP

```c
// 0x9385820775FF5704
int _GET_NUM_DATA_ENTRIES_IN_GROUP(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04500740",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_NUM_DATA_ENTRIES_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, key) -> int: FUN_1445175b0 looks up registry DAT_149e25720 (FUN_1419f8490) with FUN_142b31b90 (hashed buckets of sorted 0x28-byte entries) and returns +4 of the record; shared.cs bounds an index with it before 0x45E7400267E0181B(a,b,i,&out); what the registry holds is unknown"
}
```
