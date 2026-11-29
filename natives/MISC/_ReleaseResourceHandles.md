---
ns: MISC
confidence: rage.tools estimate low
---
## _RELEASE_RESOURCE_HANDLES

```c
// 0xC1E34A625065B4E0
void _RELEASE_RESOURCE_HANDLES(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2030",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_RELEASE_RESOURCE_HANDLES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f1ff0(&a, &b): FUN_145e53300 releases a as script resource type 0x10 (handler vfunc +0xa8) and zeroes it, then b as type 0x50 (FUN_140bd3130, or the handler when not owned); shared calls it on a stored pair and then clears both; what the types are is unknown"
}
```
