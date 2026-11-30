---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAN_PED_WEAPON

```c
// 0x3F2BDF2ECE34FAD6
void _CLEAN_PED_WEAPON(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC76A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAN_PED_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "ped component 144eda820 -> held object handle +0x18 (as GET_WEAPON_OBJECT_FROM_PED) -> stamps object component +0x18 with the current time; one shared.cs call on the player when not arrested"
}
```
