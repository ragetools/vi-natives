---
ns: PED
confidence: rage.tools estimate low
---
## _SET_SPORTS_PED_ENABLED

```c
// 0xFFE64C367C8FF442
void _SET_SPORTS_PED_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A913F0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_SPORTS_PED_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> 144a9fd50: ped component 0x20043 +0x14 bit 8; when enabling and the component exists, sets the bit and hands the object at +0x3d8 (pool 14abbe2e8) to 142da4250, else queues the component's creation (140651480, callback 144a9ff10); disabling clears the bit; sports framework calls (player,1) at activity start, (player,0) at cleanup; sorts between 0x96FB and _SET_SPORTS"
}
```
