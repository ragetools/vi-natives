---
ns: MISC
confidence: rage.tools estimate low
---
## _BLOCK_GLOBAL_SPAWN_CHECKS

```c
// 0x3D9517BF6567B0CD
void _BLOCK_GLOBAL_SPAWN_CHECKS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC6E40",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_BLOCK_GLOBAL_SPAWN_CHECKS",
 "estimate_confidence": "low",
 "estimate_evidence": "stores the bool in a global and the calling script thread id (0 when false); read by spatial query builders; only introprologue calls it, with 0"
}
```
