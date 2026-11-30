---
ns: PED
aliases: ["_SET_PED_IS_PRIORITY_TARGET"]
confidence: rage.tools estimate low
---
## _SET_PED_IS_INTERRUPTIBLE

```c
// 0xF06F288995004337
void _SET_PED_IS_INTERRUPTIBLE(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD93E0",
 "calls": 86,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_IS_INTERRUPTIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,bool): FUN_144be0e10 goes targeting component FUN_144ef6280 -> component slot 0xb and writes the bool to +0x2b8 and +0x2f2; 86 calls on combat peds after accuracy/damage-modifier setup, cleared when the ped is no longer active. Noun guessed."
}
```
