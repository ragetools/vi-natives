---
ns: PLAYER
aliases: ["GET_WORLD_POINT_OFFSET"]
confidence: rage.tools estimate low
---
## _GET_RELATIONSHIP_TIER_STAT_REWARDS

```c
// 0x4F82B1292711B1BA
Entity _GET_RELATIONSHIP_TIER_STAT_REWARDS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04501B80",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_RELATIONSHIP_TIER_STAT_REWARDS",
 "estimate_confidence": "low",
 "estimate_evidence": "Twin of 0xAFEF: same (key, key) lookup but returns the array at entry+0x30 with element size 0x10 (2-cell values); shared.cs Method_18/19 zero 16 bytes per element and index it."
}
```
