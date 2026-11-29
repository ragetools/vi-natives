---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_PATROL_STATE_FOR_ENTITY

```c
// 0xAE0CB4A1F40EDF81
int _GET_PATROL_STATE_FOR_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A84EF0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_GET_PATROL_STATE_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (byte id, entity) -> int: 1416f4880 looks the id up in hash map DAT_14a922da8/db0 (0x190-byte groups) and searches the entity there; name from the earlier estimate only"
}
```
