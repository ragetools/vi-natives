---
ns: MISC
aliases: ["REMOVE_NAVMESH_BLOCKING_AREA"]
confidence: rage.tools estimate low
---
## _REMOVE_HASHED_SUB_REQUEST

```c
// 0xE9B709953296CC38
void _REMOVE_HASHED_SUB_REQUEST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD5DA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_HASHED_SUB_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds id in Swiss-table 0x149e40d80 (same subsystem as 0xACB7), then removes sub-entry keyed by the second hash and releases the matching (id,subId) object; one wrapper call site in native.cs."
}
```
