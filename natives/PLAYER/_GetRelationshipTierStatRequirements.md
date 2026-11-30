---
ns: PLAYER
aliases: ["GET_WORLD_POINT_FORWARD"]
confidence: rage.tools estimate low
---
## _GET_RELATIONSHIP_TIER_STAT_REQUIREMENTS

```c
// 0xAFEFEECB03608D2A
Entity _GET_RELATIONSHIP_TIER_STAT_REQUIREMENTS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04501B10",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_RELATIONSHIP_TIER_STAT_REQUIREMENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "(key, key) -> 2-cell array view: binary-searches manager records by key, then 64-byte entries by second key, returns ptr/count at entry+0x20 with element size 8; shared.cs Method_15/16 take its count and index it. Same manager as 0x9615/0x7BD2."
}
```
