---
ns: PED
aliases: ["_SET_PED_PREFERRED_TRANSPORT_SEAT"]
confidence: rage.tools estimate low
---
## _SET_PED_SIDE_AIM_DIRECTION

```c
// 0xC86FEA3B3089418C
void _SET_PED_SIDE_AIM_DIRECTION(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C3A50",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_SIDE_AIM_DIRECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444eda30: ped component FUN_144da6540 +0x1098 pointer, int +0x420 = value; antiquechase passes 22 for right and 20 for left, -1 to reset; noun a guess"
}
```
