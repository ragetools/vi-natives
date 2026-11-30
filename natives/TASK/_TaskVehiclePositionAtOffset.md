---
ns: TASK
aliases: ["_TASK_VEHICLE_RAM"]
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_POSITION_AT_OFFSET

```c
// 0x8D23E81F25D0258C
void _TASK_VEHICLE_POSITION_AT_OFFSET(Entity p0, Entity p1, Entity p2, int p3, Hash p4, int p5, float p6, float p7);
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

## Research
```json
{
 "rva": "0x044C9D80",
 "calls": 30,
 "arg_cells": 11,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_POSITION_AT_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444d80e0: TASK_VEHICLE_MISSION builder with mission 0x1b fixed, task 0x1fb fields; scripts target the player's vehicle with pairs (2,1.0,-3.0),(1,0.75,-3.2),(2,0.3,-7.0): hold a lateral/rear offset; 0x6031 is used when the player is on foot"
}
```
