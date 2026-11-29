---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_PED_WATCHING_PED

```c
// 0xB8E5B1CB4CD9C024
BOOL _IS_PED_WATCHING_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0A40",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "TASK::_IS_PED_WATCHING_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_145e533a0(ped, ped): the first ped must pass FUN_144e52860; true at once when the second runs task 0xDD (FUN_145203960), otherwise builds a probe from the first ped's matrix (FUN_144dc3790, flags 0x1c) and tests the second; one call site; sorts after IS_PED_WALKING"
}
```
