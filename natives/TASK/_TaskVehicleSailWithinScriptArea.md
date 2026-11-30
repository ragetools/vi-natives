---
ns: TASK
aliases: ["_TASK_VEHICLE_SEARCH_SCRIPT_AREA"]
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_SAIL_WITHIN_SCRIPT_AREA

```c
// 0xA7AB46F8C7289882
void _TASK_VEHICLE_SAIL_WITHIN_SCRIPT_AREA(Entity p0, Entity p1, float p2, int p3, int p4, float p5, float p6, float p7, float p8, float p9, BOOL p10);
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
 "rva": "0x044CA1D0",
 "calls": 6,
 "arg_cells": 13,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_SAIL_WITHIN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "1444d65d0: resolves a script area (SCRIPT._TAG_GET_AREA) and its shape, same ctor 1418295d0 as 0x45F6; smuggler scripts pass (3-6.0, 2048, area, 5,35,1,15,-1,0) for a pilot ped in its vehicle"
}
```
