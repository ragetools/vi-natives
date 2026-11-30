---
ns: VEHICLE
aliases: ["_SET_VEHICLE_SPEEDS_UP_IN_COMBAT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_STATIONARY_AI

```c
// 0x3DF58423E9949391
void _SET_VEHICLE_STATIONARY_AI(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A947E0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Toggles bit 21 of the vehicle entity flags with callback; scripts call it after TASK._CLEAR_VEHICLE_TASKS and with ONLY_DAMAGED_BY_PLAYER on parked enemy vehicles. | third blind reading agrees: _SET_VEHICLE_STATIONARY"
}
```
