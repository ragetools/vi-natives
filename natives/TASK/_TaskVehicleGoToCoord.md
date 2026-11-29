---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_GO_TO_COORD

```c
// 0xFC3DA909062674AE
void _TASK_VEHICLE_GO_TO_COORD(Entity p0, Entity p1, Vector3 p2, float p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044C96F0",
 "calls": 3,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_GO_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, vector, float speed, int flags) -> FUN_1444d9430 -> FUN_145c3a5d0 with mission type 4 (GTA V MISSION_GOTO), radii 20.0/4.0, script task 0xcd; scripts pass 24.0/30.0 and 128/0; sorts after TASK_VEHICLE_FOLLOW, before 0xD580"
}
```
