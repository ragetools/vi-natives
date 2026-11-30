---
ns: MISC
aliases: ["_GET_PATROL_STATE_FOR_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_OBJECT_LIST_FOR_CATEGORY

```c
// 0xAE0CB4A1F40EDF81
int _GET_OBJECT_LIST_FOR_CATEGORY(int p0, Entity p1);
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
 "estimate": "MISC::_GET_OBJECT_LIST_FOR_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "byte type id -> hash map DAT_14a922da8/db0 (0x190-byte groups) via 1416f4880 with a script array built by stack_alloc (16-byte slots); scripts test the int result against 0; meaning guessed"
}
```
