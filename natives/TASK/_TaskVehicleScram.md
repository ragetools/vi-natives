---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_SCRAM

```c
// 0x8BE4B2446849EF14
void _TASK_VEHICLE_SCRAM(Entity p0, Entity p1, float p2, int p3, Entity p4, Entity p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044CA030",
 "calls": 3,
 "arg_cells": 11,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_SCRAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, speed, flags, Vehicle, Ped, bool) -> 1444d7060: resolves CVehicle twice and a CPed (optional targets), ctor 145836a20; scripts pass default targets and GET_VEHICLE_ESTIMATED_MAX_SPEED right after TASK_ENTER_VEHICLE + SET_PED_KEEP_TASK, and as the target-less boat case 3; name guessed, sorts between 0xB885 and 0x45F6"
}
```
