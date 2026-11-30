---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _DEACTIVATE_VEHICLE_FLAG_OVERRIDE

```c
// 0x6619251BCEC81237
void _DEACTIVATE_VEHICLE_FLAG_OVERRIDE(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80440",
 "calls": 265,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle,idx<12) -> FUN_144ab71e0 -> FUN_14000a670(+0x3D38,idx,4): clears priority slot 4 of the override table that 0xADABD80B915ED8C2 sets; scripts call both over indices 0..11; sits after CREATE_VOLUME_* and before DELETE_ALL_TRAINS"
}
```
