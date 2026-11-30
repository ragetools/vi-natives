---
ns: TASK
aliases: ["_TASK_VEHICLE_RIDE_IN"]
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_REMAIN_NEAR

```c
// 0x5BECFEAEC355D2C9
void _TASK_VEHICLE_REMAIN_NEAR(Entity p0, Entity p1, BOOL p2, float p3);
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
 "estimate": "TASK::_TASK_VEHICLE_REMAIN_NEAR",
 "estimate_confidence": "low",
 "estimate_evidence": "1444d7f20: task ctor 1434f87c0, float stored at +0x1fc, script task 0xd5; one call with a tag ped and tag vehicle (1, -1.0) after checking the ped is not in it; verb guessed"
}
```
