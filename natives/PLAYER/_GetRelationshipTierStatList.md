---
ns: PLAYER
aliases: ["GET_WORLD_POINT_COORDS"]
confidence: rage.tools estimate low
---
## _GET_RELATIONSHIP_TIER_STAT_LIST

```c
// 0x310E70095B7F69CA
Entity _GET_RELATIONSHIP_TIER_STAT_LIST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04501AA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_RELATIONSHIP_TIER_STAT_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142b326f0: binary search of the registry's second record set (+0x40/+0x48) by group then key, returns a 2-cell tagged value (qword +8, dword +4, tag 8); shared.cs returns it as a Cells2 getter"
}
```
