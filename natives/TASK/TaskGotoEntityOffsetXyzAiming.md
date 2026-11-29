---
ns: TASK
confidence: rage.tools estimate medium
---
## TASK_GOTO_ENTITY_OFFSET_XYZ_AIMING

```c
// 0x7BBFF09D6FE42966
void TASK_GOTO_ENTITY_OFFSET_XYZ_AIMING(Entity p0, Entity p1, BOOL p2, int p3, float p4, float p5, float p6, float p7, int p8);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:

## Research
```json
{
 "rva": "0x044C6500",
 "calls": 1,
 "arg_cells": 11,
 "return_cells": 0,
 "estimate": "TASK::TASK_GOTO_ENTITY_OFFSET_XYZ_AIMING",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among TASK_GO_TO_ENTITY_AND_AIM_AT_HATED_ENTITIES_NEAR_COORD < TASK_GO_TO_ENTITY_WHILE_AIMING_AT_COORD < TASK_GO_TO_ENTITY_WHILE_AIMING_AT_ENTITY < TASK_GO_TO_ENTITY < TASK_GOTO_ENTITY_OFFSET_XYZ_AIMING < TASK_GOTO_ENTITY_OFFSET_XY < TASK_GOTO_ENTITY_OFFSET_XY_AIMING < TASK_GRAPPLE < TASK_GUARD_ASSIGNED_DEFENSIVE_AREA; (ped, entity, bool, int, 4 floats, int) = 11 ce"
}
```
