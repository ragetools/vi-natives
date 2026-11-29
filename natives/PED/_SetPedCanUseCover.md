---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_CAN_USE_COVER

```c
// 0xB296653CEE857CE8
void _SET_PED_CAN_USE_COVER(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8500",
 "calls": 173,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_CAN_USE_COVER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_144be19e0 writes bit 6 of +0x15d4 in component FUN_1452da260; no list name in SET_PED_CAN_USE_AUTO_CONVERSATION_LOOKAT..SET_PED_CAPSULE; cover only from combat co-use, nothing new"
}
```
