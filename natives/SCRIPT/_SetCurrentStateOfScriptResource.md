---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_CURRENT_STATE_OF_SCRIPT_RESOURCE

```c
// 0xE75D1448FD3B5770
BOOL _SET_CURRENT_STATE_OF_SCRIPT_RESOURCE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C12BC0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_SET_CURRENT_STATE_OF_SCRIPT_RESOURCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (2-cell script handle, hash) -> bool: FUN_143c28100 finds the current script's resource of type 0x4c (FUN_145492b70), its object (FUN_1429ea380) and passes the hash to FUN_1401f15d0; returns whether found; scripts pass 0x5BF7F75E \"finished\" right after REMOVE_SHOCKING_EVENT; resource type 0x4c not identified"
}
```
