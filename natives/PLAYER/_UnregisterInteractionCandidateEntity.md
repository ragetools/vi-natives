---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus
---
## _UNREGISTER_INTERACTION_CANDIDATE_ENTITY

```c
// 0x4940038CC22DA48C
BOOL _UNREGISTER_INTERACTION_CANDIDATE_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0450A670",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_14450d220: resolves the entity, finds its component (SharedBy6 pool), sends message 0x3C with its id +0x6c to the interaction managers via vfunc +0xa8; scripts call it after _UNREGISTER_STANDALONE_INTERACTION on a ped. | blind second reading: _UNREGISTER_ENTITY_INTERACTION_CONTEXT"
}
```
