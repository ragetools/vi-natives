---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _FREE_PERSCHAR_PED

```c
// 0xFC813BA1F986431C
void _FREE_PERSCHAR_PED(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BCA380",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_FREE_PERSCHAR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, e.g. 'raul' 0x8576521B): FUN_145168730 record by hash, its +0x40 object -> FUN_1416fdd70(obj, 0) clears the linked ped at +0xb0; cleanup after _WARP_PED_OUT_OF_VEHICLE, before TAG releases; sorts after _FORCE_SPAWN_PERSCHAR"
}
```
