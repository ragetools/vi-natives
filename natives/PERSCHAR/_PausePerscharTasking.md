---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PAUSE_PERSCHAR_TASKING

```c
// 0x418F643703392472
void _PAUSE_PERSCHAR_TASKING(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD2C80",
 "calls": 46,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_PAUSE_PERSCHAR_TASKING",
 "estimate_confidence": "low",
 "estimate_evidence": "Perschar handle -> children of +0x48: sets +0x1a0 = 1 over the tree and releases the spawned ped's reference, the same operation 0x42C4796C12979D28 does by hash. Used at cleanup when the claimed perschar has no ped, as the alternative to despawning."
}
```
