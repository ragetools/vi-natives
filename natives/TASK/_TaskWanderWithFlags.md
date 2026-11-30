---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_WANDER_WITH_FLAGS

```c
// 0x503859E25F493741
void _TASK_WANDER_WITH_FLAGS(Ped p0, float p1, int flags);
```

## Parameters
* **p0**:
* **p1**:
* **flags**:

## Research
```json
{
 "rva": "0x044CA840",
 "calls": 41,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "FUN_1444d4dc0: a wander task built with TASK_WANDER_STANDARD's helpers, script task 0xfb (STANDARD is 0xfc); scripts pass (40000.0, 0) as GTA V passes to TASK_WANDER_STANDARD; words after WANDER guessed | third blind reading agrees: _TASK_WANDER_WITH_FLAGS"
}
```
