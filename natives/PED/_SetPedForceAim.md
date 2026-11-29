---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_FORCE_AIM

```c
// 0x5B0D5C1759968CEC
void _SET_PED_FORCE_AIM(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8DE0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_FORCE_AIM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): motion component FUN_144d9f7c0 +0x174 bit9 = b; scripts call it after SET_CURRENT_PED_WEAPON / SET_PED_COMBAT_MOVEMENT and before TASK_COMBAT_PED; bracket (SET_PED_FLEE_ATTRIBUTES, 0x1EA2 ..GAMEPLAY..); the bit's meaning is guessed"
}
```
