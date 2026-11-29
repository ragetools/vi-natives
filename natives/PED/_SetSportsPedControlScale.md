---
ns: PED
confidence: rage.tools estimate low
---
## _SET_SPORTS_PED_CONTROL_SCALE

```c
// 0x9E756C70052AED9B
void _SET_SPORTS_PED_CONTROL_SCALE(Entity p0, BOOL p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A91330",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_SPORTS_PED_CONTROL_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool, float) -> 144aa0020: ped component 0x20043 (get-or-add 14282f270 when enabling, 14520f7a0 otherwise) +0x10 bit 20 = bool with notify 0x14, and when enabling float +0xcb4 = value; sports framework 0x9EDAAB12 calls (player,1,f_7C) at start and (player,0,-1.0) at cleanup beside 0xFFE6 and 0x96FB; same component as _SET_SPORTS_PED_FLAG; the float's meaning is open"
}
```
