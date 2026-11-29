---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GAME_AIM_RANGE_FOR_PED

```c
// 0x2190BED3ECEB9AE7
void _SET_GAME_AIM_RANGE_FOR_PED(Entity p0, float p1, BOOL p2);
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
 "estimate": "PED::_SET_GAME_AIM_RANGE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float, bool) -> sports component 0x20043 (14282f270) 142db04d0: float +0xcb0 (flag bit 2) and the bool as flag bit 3, change notifications; must sort below 0x6A27 and 0x1782 _SET_GAME_OBJECT_FOR_PED; words guessed"
}
```
