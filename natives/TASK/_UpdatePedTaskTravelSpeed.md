---
ns: TASK
aliases: ["_UPDATE_PED_TASK_TARGET_PARAMS"]
confidence: rage.tools estimate low
---
## _UPDATE_PED_TASK_TRAVEL_SPEED

```c
// 0x8852786E0E699005
void _UPDATE_PED_TASK_TRAVEL_SPEED(Ped p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CBD10",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_UPDATE_PED_TASK_TRAVEL_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped task component; copies a script struct {f_8 float 0/2.0, f_C int, f_10 int} (needs f_C > 0) and applies it to the active task (helper shared with SET_PED_DESIRED_MOVE_BLEND_RATIO)"
}
```
