---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _TRY_TO_CLAIM_PERSCHAR_OWNERSHIP

```c
// 0x57C323B6CFB9608F
BOOL _TRY_TO_CLAIM_PERSCHAR_OWNERSHIP(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BDC750",
 "calls": 445,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(perschar, thread, priority)->bool: FUN_144bddbd0 returns true when the perschar is already owned by (thread, priority) (FUN_141310390), else requests ownership through FUN_142857d20 when the current owner's priority is not higher; counterpart of 56F4"
}
```
