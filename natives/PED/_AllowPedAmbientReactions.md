---
ns: PED
confidence: rage.tools estimate low
---
## _ALLOW_PED_AMBIENT_REACTIONS

```c
// 0x6442E99B24BDFAB4
void _ALLOW_PED_AMBIENT_REACTIONS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E890",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ALLOW_PED_AMBIENT_REACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): sets bit 29 of component 144eda820 +0x10 to the bool and posts an event (0x300000002) to component 1450e1520 (141137480); 0x1492C46F sets it 1 then 0 on a named ped; in the ADD_VEHICLE_UPSIDEDOWN_CHECK..ARE_ bracket (ADJUST/ALLOW/APPLY range); meaning of bit 29 unknown"
}
```
