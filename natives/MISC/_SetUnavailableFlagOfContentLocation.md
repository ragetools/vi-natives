---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_UNAVAILABLE_FLAG_OF_CONTENT_LOCATION

```c
// 0x4FE6BB85FEA33ED6
void _SET_UNAVAILABLE_FLAG_OF_CONTENT_LOCATION(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8AA0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_UNAVAILABLE_FLAG_OF_CONTENT_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, bool): thunk 0x142f68e10 finds the 0xD0 entry of location table 0x149e25070 and calls 0x141622710(entry +0x18, flag 1, bool, 2), the flag-1 path of 0xF7049FB4CE6EA969 state 1; scripts: if UNLOCK_IS_UNLOCKED then (h,0) and enable, else disable and (h,1); the unavailable reading of flag 1 rests on that call site"
}
```
