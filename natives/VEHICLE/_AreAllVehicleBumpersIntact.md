---
ns: VEHICLE
aliases: ["_ARE_ALL_PLANE_AILERONS_INTACT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ARE_ALL_VEHICLE_BUMPERS_INTACT

```c
// 0xF775565A7369F548
BOOL _ARE_ALL_VEHICLE_BUMPERS_INTACT(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7E9B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "BOOL(vehicle) in a run of vehicle condition checks next to ARE_ALL_VEHICLE_WINDOWS_INTACT in smuggler scripts; exact part unknown. | third blind reading agrees: _ARE_ALL_VEHICLE_DOORS_INTACT"
}
```
