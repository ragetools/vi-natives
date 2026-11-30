---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _REFRESH_PED_DEFAULT_TASK

```c
// 0x8A0947B3918CD635
void _REFRESH_PED_DEFAULT_TASK(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C1F80",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_1444f2040(ped): intelligence FUN_144da10f0, FUN_14044cb70 picks a task, tree +0x650 vfunc +0x40(task,5), then +0x640 vfunc +0x28; scripts call it right after configuring a guard ped (armour, config flag 164) | third blind reading agrees: _REFRESH_PED_DEFAULT_TASK"
}
```
