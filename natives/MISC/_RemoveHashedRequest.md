---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_HASHED_REQUEST

```c
// 0xACB7F5570B7A3CA0
void _REMOVE_HASHED_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD5D50",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_HASHED_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "Under lock 0x149e40d98 finds entry by hash in table 0x149e40c58 and stops it with FUN_142e855e0(entry,0); scripts pass enum hashes converted to int when a flag bit is set."
}
```
