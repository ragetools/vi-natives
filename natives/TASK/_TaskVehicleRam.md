---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_RAM

```c
// 0x8D23E81F25D0258C
void _TASK_VEHICLE_RAM(Entity p0, Entity p1, Entity p2, int p3, unsigned int p4, int p5, float p6, float p7);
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
 "estimate": "TASK::_TASK_VEHICLE_RAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, target vehicle, int, driving style, float, float, float) -> FUN_1444d80e0: FUN_1444d8230, the builder of TASK_VEHICLE_MISSION and _COORS_TARGET, with mission 0x1b fixed, then task 0x1fb fields +0x258/+0x260/+0x26c/+0x26a; what mission 0x1b is stays unknown"
}
```
