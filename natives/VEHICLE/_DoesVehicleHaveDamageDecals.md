---
ns: VEHICLE
aliases: ["_DOES_VEHICLE_HAVE_ANY_VISIBLE_DAMAGE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _DOES_VEHICLE_HAVE_DAMAGE_DECALS

```c
// 0xEF99580478F91280
BOOL _DOES_VEHICLE_HAVE_DAMAGE_DECALS(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A80E90",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves vehicle and runs a spatial scan over its per-part (0x290 stride) data returning bool. Scripts add it to a vehicle damage score with permanent deformation and other damage checks, and to a wreck test. | third blind reading agrees: _DOES_VEHICLE_HAVE_DAMAGE_DECALS"
}
```
