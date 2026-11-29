---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SET_ROBBERY_SAFE_STATE

```c
// 0xCC83D880123F409D
BOOL _SET_ROBBERY_SAFE_STATE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0446A410",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "14446b240: the object's robbery component of kind 1 (safe, the RobberySafeInfo kind), writes +0xf4 = hash (142e04d40) and refreshes 142df0ce0; scripts pass 0x11D9C27F = joaat \"empty_safe\" before the \"unlocksafe\" event"
}
```
