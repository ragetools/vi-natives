---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_FLOW_GROUP_CURRENT

```c
// 0x94A74E5AE05FE832
void _SET_FLOW_GROUP_CURRENT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C152B0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_FLOW_GROUP_CURRENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int): thunk_FUN_143335480 pushes the value into the lock-free queue at DAT_148568a78 (+0x20 free list, +0x28 slots); callers pass group hash 0x15EC0179 right after starting it with C6C5 (func_03FD89), or a record's hash; meaning of the queue unknown; sorts after _SET_FACTION_CRIME_FOR_ENTITY (BB22), before C393"
}
```
