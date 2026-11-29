---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_WANDER_WITH_STYLE

```c
// 0x4ADD532BD741B248
void _TASK_WANDER_WITH_STYLE(Entity p0, Any* p1, float p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044CA920",
 "calls": 23,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "TASK::_TASK_WANDER_WITH_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, 2-cell value, float, int) -> FUN_1444d48b0: wander task via FUN_1431c7fd0 and the same helpers, script task 0xfd (between STANDARD 0xfc and SWIM 0xfe); scripts pass (..., -3.0f or 40000.0f, 1 or 14); sorts after 0x5038; words guessed"
}
```
