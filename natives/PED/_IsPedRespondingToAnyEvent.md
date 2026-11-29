---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_PED_RESPONDING_TO_ANY_EVENT

```c
// 0x0743EC0CBF36EAA5
BOOL _IS_PED_RESPONDING_TO_ANY_EVENT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD15B0",
 "calls": 71,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> FUN_144be71c0: event type from decision maker FUN_144fdf400+0x330 (FUN_144f3ad10) or from running task 0x72 (+0x678 -> +0x10); true when the type is non-zero and not 0x2d, 0x48 or 0x7d; sorts just below IS_PED_RESPONDING_TO_EVENT, no list name between IS_PED_RELOADING and it"
}
```
