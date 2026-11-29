---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_PREFERRED_TRANSPORT_SEAT

```c
// 0xC86FEA3B3089418C
void _SET_PED_PREFERRED_TRANSPORT_SEAT(Entity p0, int p1);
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
 "estimate": "PED::_SET_PED_PREFERRED_TRANSPORT_SEAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int) -> FUN_1444eda30: the ped's player component (FUN_144da6540) +0x1098 pointer, int +0x420 = value; scripts pass the player and 20; name is the earlier estimate, unverified"
}
```
