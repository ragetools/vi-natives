---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _HAS_MAP_STATE_PENDING_CHANGE

```c
// 0x6D433D5A67282592
BOOL _HAS_MAP_STATE_PENDING_CHANGE(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C19C00",
 "calls": 332,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "same record as D27A: returns 1 while current +0x130 != target +0x134, a pending change is held at +0x138/+0x140 or an item of the +0x1c list is not ready; scripts wait on it after switching a key (0x602B5BFD x68); noun as for EB25"
}
```
