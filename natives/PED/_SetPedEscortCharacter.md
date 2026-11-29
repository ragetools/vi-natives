---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_ESCORT_CHARACTER

```c
// 0x27BE6103257184C7
void _SET_PED_ESCORT_CHARACTER(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8240",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_ESCORT_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, hash): FUN_143cdd1d0 writes the int to +0x1040 of component 0x2000f (adds the component when missing); scripts pass character hashes lucia 0x2FE5AF54, rosebud, cullen or 0, paired with 0x55B5 in one flag-option switch; role of the character is a guess; bracket SET_PED_DEFENSIVE_SPHERE_ATTACHED_TO_ENTITY..SET_PED_FIRING_PATTERN"
}
```
