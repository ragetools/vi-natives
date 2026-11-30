---
ns: TASK
aliases: ["_TASK_WANDER_WITH_STYLE"]
confidence: rage.tools estimate low
---
## _TASK_WANDER_WITH_SETTINGS

```c
// 0x4ADD532BD741B248
void _TASK_WANDER_WITH_SETTINGS(Entity p0, Any p1, float p2, int p3);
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
 "estimate": "TASK::_TASK_WANDER_WITH_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444d48b0: wander task via the navmesh/wander helpers, script task 0xfd; scripts pass a struct {f_8=0.5, f_C=1, f_10=1} then (40000.0,0) or (-3.0,1) for a group leader; noun guessed"
}
```
