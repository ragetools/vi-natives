---
ns: PLAYER
aliases: ["_GET_RESOURCE_ITEM_KEY"]
confidence: rage.tools estimate low
---
## _GET_RELATIONSHIP_TIER_STAT_ENTRY

```c
// 0x7BD20023EF9828A2
Entity _GET_RELATIONSHIP_TIER_STAT_ENTRY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04501A30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_RELATIONSHIP_TIER_STAT_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "same FUN_142b325d0 sub-entry, bounds index < +4, returns a 2-cell tagged value (qword +0x10, dword +0xc of the stride-0x18 entry, tag 4); shared.cs wraps it in a data value object"
}
```
