---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_EXPANDED_KIT_HASHES

```c
// 0x8A7A172421D89484
Any _GET_EXPANDED_KIT_HASHES(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E856A0",
 "calls": 60,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_EXPANDED_KIT_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (byte db, kitHash) -> HashString[] (class 0xFB9ED3D410EDB0D9): kit lookup 140065fb0, 143e46030 gathers up to 0x28 hashes (attribute 0x1C65C1AA, then 143e46320/143e46410 expansion); called (0, hash) next to ITEMDATABASE checks"
}
```
