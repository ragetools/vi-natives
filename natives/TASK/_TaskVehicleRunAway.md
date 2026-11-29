---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_RUN_AWAY

```c
// 0xC794B27456A4CCE0
void _TASK_VEHICLE_RUN_AWAY(Entity p0, Entity p1, float p2, int p3, float p4, float p5);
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
 "rva": "0x044C9F10",
 "calls": 4,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_RUN_AWAY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, 10.0, 2048, 2.0, 15.0) -> 1444d7830: CVehicle, vehicle task ctor 1457ca230 given through 141854450/141b7e490; script checks GET_SCRIPT_TASK_STATUS(ped, 214=0xd6) before reissuing it, in the branch where the ped is not sent to TASK_FLEE_COORD on foot; flee-in-vehicle reading rests on that site"
}
```
