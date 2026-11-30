---
ns: PED
aliases: ["_SET_GAME_AIM_RANGE_FOR_PED"]
confidence: rage.tools estimate low
---
## _SET_FORCED_FACING_ANGLE

```c
// 0x2190BED3ECEB9AE7
void _SET_FORCED_FACING_ANGLE(Ped p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8F850",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_FORCED_FACING_ANGLE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,float,bool): ped component 0x20043 (_SET_SPORTS_PED_FLAG-shared) via 142db04d0: float +0xcb0 (dirty bit 2) and bool as bit 3 of +0x10, then resets the two target slots; one script passes a stored value with 1."
}
```
