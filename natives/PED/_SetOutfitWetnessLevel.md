---
ns: PED
confidence: rage.tools estimate low
---
## _SET_OUTFIT_WETNESS_LEVEL

```c
// 0xF035151831499B64
void _SET_OUTFIT_WETNESS_LEVEL(Ped p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD75C0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_OUTFIT_WETNESS_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,float): FUN_144be2720 stores the float at +0x3a8 of the sweat/wetness component (shared with _CLEAR_PED_SWEAT, CLEAR_PED_WETNESS, PERSCHAR dirt natives); scripts set 0 or 0.2 beside 0x93CA in grooming sequences."
}
```
