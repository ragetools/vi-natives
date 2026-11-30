---
ns: MISC
aliases: ["_GET_NUM_DATA_ENTRIES_IN_GROUP"]
confidence: rage.tools estimate low
---
## _GET_NUM_LOCATION_LINK_IDS

```c
// 0x9385820775FF5704
int _GET_NUM_LOCATION_LINK_IDS(int p0, int p1);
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
 "estimate": "MISC::_GET_NUM_LOCATION_LINK_IDS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445175b0: registry DAT_149e25720 hashed bucket of key, binary search of sorted 0x28-byte entries for group, returns +4 (count); shared.cs bounds the index passed to 0x45E7400267E0181B with it"
}
```
