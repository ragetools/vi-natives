---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_ORBIT_TASK_HEIGHT

```c
// 0x6670D09317835129
void _SET_ORBIT_TASK_HEIGHT(Vehicle p0, float p1);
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
 "estimate": "TASK::_SET_ORBIT_TASK_HEIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444edcb0: heli only (type 5), finds vehicle task 0x214 and stores the value at +0x474; billionairepenthouse passes a target z coordinate; task noun a guess"
}
```
