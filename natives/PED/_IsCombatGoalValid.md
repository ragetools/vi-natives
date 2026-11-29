---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_COMBAT_GOAL_VALID

```c
// 0x4EB19B40E527C81E
BOOL _IS_COMBAT_GOAL_VALID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3E60",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> bool: 140a0f4b0(hash) != 0, the definition lookup 0x8CC3 (set ped combat goal) uses; scripts test goals 0x624B68CA/0x1447EC7F: if true 0xACB7(goal) (remove), if false 0x93A6 (TAG get-or-add combat goal); COMBAT sorts between _IS_CLOCK_PAUSED and IS_DOOR_CLOSED"
}
```
