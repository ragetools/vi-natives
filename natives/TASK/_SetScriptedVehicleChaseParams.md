---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_SCRIPTED_VEHICLE_CHASE_PARAMS

```c
// 0xA012FE5FF833DC7F
void _SET_SCRIPTED_VEHICLE_CHASE_PARAMS(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044C3C40",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "TASK::_SET_SCRIPTED_VEHICLE_CHASE_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int, float) -> FUN_1444ed8d0: vehicle task 0x1f1 via FUN_1408a3b20; scripts pass 2500 and 30.0 right after SET_TASK_VEHICLE_CHASE_IDEAL_PURSUIT_DISTANCE and 0xD62F; must sort after 0x80F0 and before SET_SEQUENCE_TO_REPEAT"
}
```
