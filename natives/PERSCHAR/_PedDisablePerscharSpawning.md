---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PED_DISABLE_PERSCHAR_SPAWNING

```c
// 0x42C4796C12979D28
void _PED_DISABLE_PERSCHAR_SPAWNING(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD2BE0",
 "calls": 197,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_PED_DISABLE_PERSCHAR_SPAWNING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> FUN_1416c3fe0(pc,1): sets +0x1A0 over the node tree, releasing the spawned ped's reference (FUN_141102d60) and resetting its +0x1fc/+0x204; twin 0x5B6ECB8753541626 (next handler) sets 0; used with _DISABLE_PERSISTENT_CHARACTER and _FORCE_DESPAWN_PERSCHAR; after _NAVMESH_IS_SWAP_ACTIVE; words guessed"
}
```
