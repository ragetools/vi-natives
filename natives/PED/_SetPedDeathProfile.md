---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_DEATH_PROFILE

```c
// 0x762C1D88D60CAC6E
void _SET_PED_DEATH_PROFILE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8830",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_DEATH_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,hash): FUN_144be17a0 stores the hash at +0x528 of incapacitation component 0x15 (created when missing), accepted only if found in a 0xd8-byte record table (or 0); prologue passes Hash(\"player\") and 0x683AE888 with _SET_TOTAL_PED_DAMAGE_FROM_AI."
}
```
