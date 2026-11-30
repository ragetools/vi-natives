---
ns: PED
confidence: rage.tools estimate low
---
## _SET_SPORTS_PED_CONTROL_SCALE

```c
// 0x9E756C70052AED9B
void _SET_SPORTS_PED_CONTROL_SCALE(Ped p0, BOOL p1, float p2);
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
 "estimate_evidence": "(ped, bool, float): ped component 0x20043 (same as _SET_SPORTS_PED_FLAG, added via 14282f270 when enabling) +0x10 bit 20 = bool, notify 0x14, and +0xcb4 = float when enabling; called on the player with (1, value) / (0, -1.0)"
}
```
