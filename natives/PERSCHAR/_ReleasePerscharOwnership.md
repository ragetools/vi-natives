---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _RELEASE_PERSCHAR_OWNERSHIP

```c
// 0x56F4844DF08DFD65
BOOL _RELEASE_PERSCHAR_OWNERSHIP(Entity p0, int p1, int p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04BD3D00",
 "calls": 655,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(perschar, ownerThread, ownerPriority, newThread, newPriority)->bool: FUN_141310340 checks current owner==(thread,priority), then hands ownership to (newThread,newPriority) via FUN_142857d20 or clears it (FUN_141310470) and sends net message 0x2b; scripts call (pc, GET_ID_OF_THIS_THREAD(), 11, 0, 255) to release; pair of 57C3"
}
```
