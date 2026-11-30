---
ns: PERSCHAR
aliases: ["_PED_DISABLE_PERSCHAR_SPAWNING"]
confidence: rage.tools estimate low
---
## _PAUSE_PERSCHAR_BY_HASH

```c
// 0x42C4796C12979D28
void _PAUSE_PERSCHAR_BY_HASH(Hash p0);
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
 "estimate": "PERSCHAR::_PAUSE_PERSCHAR_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Perschar info by hash (FUN_144fcd1c0) -> sets +0x1a0 = 1 over the node tree, releasing the spawned ped's streaming reference (FUN_1405876f0); the by-handle twin is 0x418F643703392472. Scripts call it before _DISABLE_PERSISTENT_CHARACTER of the same names."
}
```
