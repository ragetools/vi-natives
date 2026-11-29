---
ns: PED
confidence: rage.tools estimate low
---
## _PED_WAS_SPAWNED_BY_PERSCHAR

```c
// 0x47923DFE602C8727
BOOL _PED_WAS_SPAWNED_BY_PERSCHAR(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD3480",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_PED_WAS_SPAWNED_BY_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle, unused) -> FUN_144be6010 builds a query with FUN_142655130 and FUN_14265a350; one call with the result unused; earlier estimate, sorts between _PED_WAS_KILLED_BY_HEADSHOT and PLAY_FACIAL_ANIM"
}
```
