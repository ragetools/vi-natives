---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _TASK_VEHICLE_WANDER

```c
// 0x1F53806E0A62C08E
void _TASK_VEHICLE_WANDER(Vehicle p0, int drivingFlags);
```

## Parameters
* **p0**:
* **drivingFlags**:

## Research
```json
{
 "rva": "0x04A95F60",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Builds a vehicle-level task (60/100 speeds, flags default 0x104083 overridden by the arg) from a pool and gives it to the vehicle; scripts call it right after starting a waypoint recording playback. | blind second reading: _TASK_VEHICLE_WANDER_WITH_STYLE"
}
```
