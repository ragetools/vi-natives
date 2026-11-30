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
 "estimate_evidence": "(2-cell handle, hash) -> BOOL: under a lock finds the current script's resource of type 0x4C (FUN_145492b70), its object (FUN_1429ea380) and passes the hash to FUN_1401f15d0; returns whether it was found. Scripts pass Hash(\"finished\") after REMOVE_SHOCKING_EVENT."
}
```
