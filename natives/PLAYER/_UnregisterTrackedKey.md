---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNREGISTER_TRACKED_KEY

```c
// 0x3DF5AF260BEF017B
void _UNREGISTER_TRACKED_KEY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A9A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_TRACKED_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int lo, int hi) -> FUN_14450d150 -> FUN_1429e5d10(&lo, &hi): a 64-bit key split into two cells; shared calls it right after removing the same key from a script collection (Method_20); the target table was not read; sorts after _UNREGISTER_STANDALONE_INTERACTION"
}
```
