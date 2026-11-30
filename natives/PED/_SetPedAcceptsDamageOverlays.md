---
ns: PED
aliases: ["_SET_OVERRIDE_PED_BLOOD_FLAGS"]
confidence: rage.tools estimate low
---
## _SET_PED_ACCEPTS_DAMAGE_OVERLAYS

```c
// 0xCB20DACD0159ED93
void _SET_PED_ACCEPTS_DAMAGE_OVERLAYS(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7650",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_ACCEPTS_DAMAGE_OVERLAYS",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,bool): FUN_144be2700 on the ped damage component (FUN_140938fd0, shared with CLEAR_PED_BLOOD_DAMAGE) clears bits 0xE of +0x1408 when true, sets them when false; one getaway script toggles it 1/0 on a perschar ped."
}
```
