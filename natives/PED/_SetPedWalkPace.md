---
ns: PED
aliases: ["_SET_PED_WALK_STYLE"]
confidence: rage.tools estimate low
---
## _SET_PED_WALK_PACE

```c
// 0x8FF7D24E3A0C8899
void _SET_PED_WALK_PACE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDAA60",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_WALK_PACE",
 "estimate_confidence": "low",
 "estimate_evidence": "Navigation component (shared with _SET_PED_PATH_PROFILE) +0x1610 = hash when non-zero. Scripts pass Hash(\"slow\") before TASK_WANDER_STANDARD and Hash(\"brisk\") with TASK_USE_SCENARIO_POINT."
}
```
