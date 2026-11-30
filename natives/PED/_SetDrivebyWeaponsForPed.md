---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DRIVEBY_WEAPONS_FOR_PED

```c
// 0x6B7AB5B6B0A7B729
void _SET_DRIVEBY_WEAPONS_FOR_PED(Ped p0, Hash p1, Hash p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8F1C0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_DRIVEBY_WEAPONS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,hash,hash): ped component slot 0x40 (144ef6280) +0x13c and +0x140 = the two hashes; scripts call it right after _GIVE_WEAPON_COLLECTION_TO_PED with two weapon-like hashes."
}
```
