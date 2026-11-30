---
ns: PLAYER
aliases: ["UPDATE_PLAYER_OUTFIT"]
confidence: rage.tools estimate low
---
## _UNREGISTER_TRACKED_OBJECT

```c
// 0x49FA947272EDF6CF
void _UNREGISTER_TRACKED_OBJECT(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A9F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_TRACKED_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "(handle) -> 141ab2840 swap-removes from global list 147bc4e28 the entry whose object id matches handle+0x10; sibling list of 0x3DF5's; shared calls it from a Method_5 teardown with a global handle"
}
```
