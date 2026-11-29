---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_DEFEND_AGAINST_PED

```c
// 0x204C99396C7344D9
void _TASK_DEFEND_AGAINST_PED(Entity p0, Entity p1, BOOL p2, float p3, float p4, float p5);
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
 "rva": "0x044C4AF0",
 "calls": 11,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "TASK::_TASK_DEFEND_AGAINST_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, ped, bool, float, float, float) -> FUN_1444ea700: task type 0x17a from pool DAT_14ab56668 (ctor FUN_144a30fa0, target +0x110, floats +0x1b8..+0x1c0), script task 0x20 (TASK_COWER 0x1c < 0x20 < TASK_DROP_CARRIED_ENTITY 0x28); scripts pass distances (0,2,7,15) against the player; behaviour not confirmed"
}
```
