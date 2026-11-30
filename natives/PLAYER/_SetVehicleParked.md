---
ns: PLAYER
aliases: ["_SET_VEHICLE_REACHABLE_BY_PLAYER"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_PARKED

```c
// 0xB38E458478468B1A
void _SET_VEHICLE_PARKED(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508F50",
 "calls": 96,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_VEHICLE_PARKED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145e539c0: true gets/creates the vehicle's 0x30023 component, looks up the nearest node within 300 m of its position and, unless it lies inside one, calls FUN_140c8c650(comp,1,...); false calls it with 0. Scripts set 1 next to door locks/alarm."
}
```
