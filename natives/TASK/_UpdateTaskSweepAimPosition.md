---
ns: TASK
aliases: ["UPDATE_TASK_SWEEP_AIM_POSITION", "_UPDATE_SCRIPT_INSTANCE_COORDS"]
confidence: rage.tools estimate low
---
## _UPDATE_TASK_SWEEP_AIM_POSITION

```c
// 0x2018D503E01EC7B9
void _UPDATE_TASK_SWEEP_AIM_POSITION(Ped p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96C70",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "TASK::_UPDATE_TASK_SWEEP_AIM_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "145b3b7c0 keys the guid, finds the instance record in DAT_14a922d10 (14554fa30) and stores the vector (1456f42e0); not a task native despite the scripthook guess. gamemodes calls it before 0x14DE.",
 "scripthook_vi_guess": "UPDATE_TASK_SWEEP_AIM_POSITION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
