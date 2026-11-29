---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_WANDER

```c
// 0x1F53806E0A62C08E
void _TASK_VEHICLE_WANDER(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A95F60",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_WANDER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, driving flags default 0x104083) -> FUN_144a99cc0: builds a vehicle-level task (vtable 0x146714218, 60.0/100.0 speeds, 4.0, -1.0) from pool DAT_14ab56668 and gives it to the vehicle with no ped and no target (FUN_141a80980, FUN_143b86e80); scripts call it after _CLEAR_VEHICLE_TASKS or 0xCB8C91AA3CBCB939(route) with styles 0x100225, 0x104017, 33024; after TASK_VEHICLE_FOLLO"
}
```
