---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_PED_INSIDE_VEHICLE_OF_TYPE

```c
// 0x24A8C3D71998EF09
BOOL _IS_PED_INSIDE_VEHICLE_OF_TYPE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF6050",
 "calls": 95,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "142146480: the ped's vehicle (144e58980 or component), then a switch on arg 0..8 over vehicle type byte +0xFA (0: type 1 or 5..6, others ranges or model checks); the name must sort after IS_PED_IN_VEHICLE, so IS_PED_IN_VEHICLE_OF_TYPE is impossible"
}
```
