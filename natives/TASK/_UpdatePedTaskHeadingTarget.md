---
ns: TASK
confidence: rage.tools estimate low
---
## _UPDATE_PED_TASK_HEADING_TARGET

```c
// 0x23484B47EED61BC4
void _UPDATE_PED_TASK_HEADING_TARGET(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CBBE0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_UPDATE_PED_TASK_HEADING_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float): ped component FUN_144dd79f0 (the one _CLEAR_PED_DESIRED_MOVE_BLEND_RATIO uses); builds target struct vtable 0x1466e16e8 (default 40000.0f), FUN_1411f2b40 stores the float, FUN_14184cce0 applies it to the task tree (FUN_14529f360) and queues it at component +0x14c0; scripts pass a heading in radians (normalised to 0..2pi, -2.894); task family unknown"
}
```
