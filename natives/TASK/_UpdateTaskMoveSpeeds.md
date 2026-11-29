---
ns: TASK
confidence: rage.tools estimate low
---
## _UPDATE_TASK_MOVE_SPEEDS

```c
// 0xA15B990021F374EB
void _UPDATE_TASK_MOVE_SPEEDS(Entity p0, float p1, float p2, float p3, float p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044CBF10",
 "calls": 54,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "TASK::_UPDATE_TASK_MOVE_SPEEDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, 5 floats): same task 0xDE lookup as 0xC554, FUN_144b789f0 stores five floats (20/50/4, 5/2, -1, -1, -1 or 3.0); called right before 0xC554 and after GET_PED_WAYPOINT_PROGRESS checks; float meanings guessed"
}
```
