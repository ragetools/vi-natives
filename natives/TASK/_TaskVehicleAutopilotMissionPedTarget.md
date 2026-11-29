---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_VEHICLE_AUTOPILOT_MISSION_PED_TARGET

```c
// 0xA295A3E7493C5D63
void _TASK_VEHICLE_AUTOPILOT_MISSION_PED_TARGET(Entity p0, Entity p1, float p2, int p3, int p4, float p5);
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
 "rva": "0x044C8E40",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "(vehicle, entity, float speed, int style, int mission, float) -> FUN_1444db940 -> FUN_1444dba00 like 0x4930 but with an entity target; scripts pass the player, 80.0, a style, mission 1/5 and 10.0 (the coord form 0x4930 is the else branch); COORS < PED keeps the handler order"
}
```
