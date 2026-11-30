---
ns: TASK
aliases: ["_TASK_VEHICLE_RUN_AWAY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_VEHICLE_SAIL_AROUND

```c
// 0xC794B27456A4CCE0
void _TASK_VEHICLE_SAIL_AROUND(Ped p0, Vehicle p1, float radius, int flags, float min_dist, float max_dist);
```

## Parameters
* **p0**:
* **p1**:
* **radius**:
* **flags**:
* **min_dist**:
* **max_dist**:

## Research
```json
{
 "rva": "0x044C9F10",
 "calls": 4,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "Vehicle class 9-11 only (boat-like), reaches the sail-to-coord helper; smuggler plane recovery calls it after a script task 214 status check. | third blind reading agrees: _TASK_VEHICLE_SAIL_FORWARD"
}
```
