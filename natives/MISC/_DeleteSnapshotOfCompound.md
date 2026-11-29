---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _DELETE_SNAPSHOT_OF_COMPOUND

```c
// 0x79A0E2D3F1CB9FAA
BOOL _DELETE_SNAPSHOT_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C07130",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(compound hash, key) -> bool: thunk 142afada0 removes the (compound,key) entry from the 0x50-byte list DAT_147bd1c70 that A95A creates and returns whether one went; DELETE_ENTITY < DELETE_S < DESTROY_TRACKED_POINT"
}
```
