---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_CAN_USE_COVER

```c
// 0xB296653CEE857CE8
void _SET_PED_CAN_USE_COVER(Ped p0, BOOL p1);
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
 "estimate_evidence": "(ped,bool): FUN_144be19e0 writes bit 6 of +0x15d4 in the combat component shared with SET_COMBAT_FLOAT/_SET_PED_ACCURACY_PROFILE; scripts set 0 among combat setup (defensive area, combat style, REGISTER_TARGET). Cover noun guessed."
}
```
