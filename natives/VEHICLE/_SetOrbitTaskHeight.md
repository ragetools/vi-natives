---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_ORBIT_TASK_HEIGHT

```c
// 0x6670D09317835129
void _SET_ORBIT_TASK_HEIGHT(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C37F0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_ORBIT_TASK_HEIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> FUN_1444edcb0: heli only (type 5), vehicle task 0x214 via FUN_1408a3b20, stores the float; scripts pass a z coordinate; task noun a guess"
}
```
