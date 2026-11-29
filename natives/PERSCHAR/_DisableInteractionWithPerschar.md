---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _DISABLE_INTERACTION_WITH_PERSCHAR

```c
// 0x1A5345CF00FBC741
void _DISABLE_INTERACTION_WITH_PERSCHAR(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC95A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_DISABLE_INTERACTION_WITH_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar, hash): perschar record FUN_144fcd1c0, FUN_14285b810(rec, hash, 1) adds the hash to its list +0x198 (count +0x194); 0x3E8F is the same with 0 (removes); literal 0x017EAB29 unresolved; 'interaction' is the earlier estimate, the list's use is unknown"
}
```
