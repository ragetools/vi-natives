---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_RIDE_IN

```c
// 0x5BECFEAEC355D2C9
void _TASK_VEHICLE_RIDE_IN(Entity p0, Entity p1, BOOL p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C9E20",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_RIDE_IN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, CDynamicEntity, bool, float -1) -> 1444d7f20: task ctor 1434f87c0, float +0x1fc, script task 0xd5 via 141a5f680 (0xC794 is 0xd6, so it sorts just before it); one call site (tag ped 0x6B971471, tag vehicle 0x5CB8F368, 1, -1.0); verb guessed"
}
```
