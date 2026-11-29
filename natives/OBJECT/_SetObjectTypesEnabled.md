---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_OBJECT_TYPES_ENABLED

```c
// 0x3A5FF20611E0852E
void _SET_OBJECT_TYPES_ENABLED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17750",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_TYPES_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 2-cell script array of hashes + byte -> 144c192e0: each hash set in manager DAT_14aae3828 (14293f820, flag 1); 0x95B2 next does the same through 144c192a0; callers pass 1 or 2 from a game-mode event handler; follows SET_OBJECT_TINT_INDEX; the manager is not identified (the packet's entity reading of arg 0 is wrong)"
}
```
