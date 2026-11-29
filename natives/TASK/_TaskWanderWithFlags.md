---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_WANDER_WITH_FLAGS

```c
// 0x503859E25F493741
void _TASK_WANDER_WITH_FLAGS(Entity p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CA840",
 "calls": 41,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "TASK::_TASK_WANDER_WITH_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float, int) -> FUN_1444d4dc0: a wander task (FUN_141322380, then FUN_1418b5bc0 and FUN_1438d0770 as in TASK_WANDER_STANDARD) with script task 0xfb (STANDARD is 0xfc); scripts pass 40000.0f, 0 as GTA V passes to TASK_WANDER_STANDARD; must sort after TASK_WANDER_SWIM; words after WANDER guessed"
}
```
