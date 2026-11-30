---
ns: STATS
aliases: ["_STAT_HUNTER_PAYMENT"]
confidence: rage.tools estimate low
---
## _STAT_HUNTER_PED_SOLD

```c
// 0x0D26F145E9363803
void _STAT_HUNTER_PED_SOLD(Entity p0, Entity p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04463C00",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "STATS::_STAT_HUNTER_PED_SOLD",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the first ped, maps its model/character via 14332b840, then posts via the same 14447cb40/143334dc0 path as 0x64582A4F; callers pass two peds and an int64 amount (500), then a 0xF16FCDE3 code."
}
```
