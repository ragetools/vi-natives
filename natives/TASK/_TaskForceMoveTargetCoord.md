---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_FORCE_MOVE_TARGET_COORD

```c
// 0xF3B516B4BECDC0B1
void _TASK_FORCE_MOVE_TARGET_COORD(Entity p0, Vector3 p1, int p2, int p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044C59B0",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "TASK::_TASK_FORCE_MOVE_TARGET_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vector, int ms, int, bool) -> FUN_1444e7950: finds the ped's task 0x152 in the move tree (component +0x650), or FUN_142c32c10's task, and rewrites its target (FUN_141814b40, FUN_141096890 / vfunc +0x428) with time ms*0.001 (-1 default) via FUN_141832e90; it creates no task; sorts after TASK_FORCE_MOTION_STATE"
}
```
