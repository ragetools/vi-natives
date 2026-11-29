---
ns: PED
confidence: rage.tools estimate low
---
## _SET_FORCE_PED_DAMAGE_FLAG

```c
// 0x08ADEC6B6C8DF312
void _SET_FORCE_PED_DAMAGE_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6CF0",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_FORCE_PED_DAMAGE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): damage-modifier component (get-or-create FUN_144bdd5b0 when true, FUN_144bdd700 when false) +0x41 = b; used near headshot slow-cam and execution scenes; after 0x9BA0 and before SET_FORMATION_AUTO_ASSIGN_POSITION; meaning of +0x41 not found"
}
```
