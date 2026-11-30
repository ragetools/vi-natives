---
ns: SCRIPT
aliases: ["_UNREGISTER_INTERACTIVE_FOCUS"]
confidence: rage.tools estimate low
---
## _UNLOAD_REFERENCED_HANDLE

```c
// 0x0F47A25C1177B3F4
void _UNLOAD_REFERENCED_HANDLE(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A3C0",
 "calls": 1739,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_UNLOAD_REFERENCED_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1420f4860(int* h): releases a ref-counted pooled handle (two pools 0x149e24f58/60, one entity-backed) and zeroes the variable; 1739 cleanup calls guarded by 0xC1E6 validity; paired with 0xD576 in one script."
}
```
