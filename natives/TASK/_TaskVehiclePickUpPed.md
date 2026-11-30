---
ns: TASK
aliases: ["_TASK_VEHICLE_PASSENGER_TO_COORD"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_VEHICLE_PICK_UP_PED

```c
// 0x02E327438D4413F4
void _TASK_VEHICLE_PICK_UP_PED(Entity driver, Entity p1, Entity p2, Vector3 coords, float speed, int driving_flags, int mode, BOOL toggle_a, BOOL toggle_b, Vector3 offset);
```

## Parameters
* **driver**:
* **p1**:
* **p2**:
* **coords**:
* **speed**:
* **driving_flags**:
* **mode**:
* **toggle_a**:
* **toggle_b**:
* **offset**:

## Research
```json
{
 "rva": "0x044C9CA0",
 "calls": 5,
 "arg_cells": 15,
 "return_cells": 0,
 "evidence": "Builds a drive task with driver, vehicle, target ped, destination, speed and flags; clubvideo script calls it after TASK_VEHICLE_DRIVE_TO_DESTINATION in a sequence to collect the ped. | third blind reading agrees: _TASK_VEHICLE_PICK_UP_PED"
}
```
