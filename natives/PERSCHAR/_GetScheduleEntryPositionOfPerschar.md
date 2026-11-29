---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCHEDULE_ENTRY_POSITION_OF_PERSCHAR

```c
// 0x55F1D23C9ED49CB5
Vector3 _GET_SCHEDULE_ENTRY_POSITION_OF_PERSCHAR(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCE790",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "(perschar handle, entry index) -> Vector3 from the schedule (+0x28 -> +0x48 entry, FUN_1409a68c0 / FUN_140579000 / FUN_1413b13e0); scripts warp the ped there (0x15D53BB6, 0x8A3BB2FC); sorts after 0x36D5 and 0x1124"
}
```
