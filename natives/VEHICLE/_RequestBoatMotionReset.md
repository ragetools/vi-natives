---
ns: VEHICLE
aliases: ["_REPAIR_VEHICLE_SUBSYSTEMS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REQUEST_BOAT_MOTION_RESET

```c
// 0x0FD5071A3B9FCF98
void _REQUEST_BOAT_MOTION_RESET(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D510",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves vehicle, resets a boat sub-state (zeroes 0xe0 and 0x100 blocks), sets the buoyancy scale to 1,1. Called right after the boat is created in the intro boat chase. Name chosen to fit the sort window. | third blind reading agrees: _REQUEST_BOAT_BUOYANCY_RESET"
}
```
