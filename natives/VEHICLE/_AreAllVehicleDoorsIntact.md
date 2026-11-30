---
ns: VEHICLE
aliases: ["_ARE_ALL_PLANE_ELEVATORS_INTACT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ARE_ALL_VEHICLE_DOORS_INTACT

```c
// 0x1D91856CFCC36D71
BOOL _ARE_ALL_VEHICLE_DOORS_INTACT(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7EA10",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "BOOL(vehicle) in the same run of vehicle damage checks as ARE_ANY_VEHICLE_WHEELS_DESTROYED; exact part unknown. | third blind reading agrees: _ARE_ALL_VEHICLE_ENGINES_INTACT"
}
```
