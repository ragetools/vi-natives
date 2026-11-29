---
ns: TASK
confidence: rage.tools estimate medium
---
## _TASK_DISEMBARK_VEHICLE

```c
// 0x4A5BE6D558397AB4
void _TASK_DISEMBARK_VEHICLE(Entity p0, Entity p1, int p2, int p3, float p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x04BF9D30",
 "calls": 15,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "TASK::_TASK_DISEMBARK_VEHICLE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among STOP_SCRIPTED_PED_AMBIENT_SPEECH < SWAP_DRIVER_SEAT < TAKE_OWNERSHIP_OF_ANIM_SCENE < TASK_BOARD_VEHICLE < TASK_DISEMBARK_VEHICLE < TASK_COMBAT_PED_AT_COORDS < TASK_DRIVE_BY < TASK_ENTER_COVER < TASK_ENTER_TRANSPORT; 144bfd0f0: (ped, vehicle or the ped's vehicle 144dd7510, timeout -1/>0, seat checked with 141ca78d0/14092e5c0, speed float, flags) builds a vehicl"
}
```
