---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_SEARCH_AREA

```c
// 0x45F6FB2EF464C2C6
void _TASK_VEHICLE_SEARCH_AREA(Entity p0, Entity p1, float p2, unsigned int p3, Vector3 p4, Vector3 p5, float p6, float p7, float p8, float p9, BOOL p10);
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
* **p8**:
* **p9**:
* **p10**:

## Research
```json
{
 "rva": "0x044CA0E0",
 "calls": 3,
 "arg_cells": 15,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_SEARCH_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, speed, flags 0x100014, coordA, coordB, 2,3,2,3, bool) -> 1444d6c20: vehicle task ctor 1418295d0 (the same class 0xA7AB builds) bounded by two coords (1451b9ca0 x2); 0xA7AB is the script-area form, so this is the box form; verb guessed"
}
```
