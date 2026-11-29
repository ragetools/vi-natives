---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _ENABLE_INTERACTION_WITH_PERSCHAR

```c
// 0x3E8F3BB39AFBBFDF
void _ENABLE_INTERACTION_WITH_PERSCHAR(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC9B00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_ENABLE_INTERACTION_WITH_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar, hash): FUN_144fcd1c0 record, FUN_14285b810(rec, hash, 0) removes the hash from list +0x198; pair of 0x1A53; sorts before _ENABLE_PERSISTENT_CHARACTER"
}
```
