---
ns: VEHICLE
confidence: rage.tools exe-behaviour
---
## _DOES_VEHICLE_HAVE_DOOR

```c
// 0x668E1BDBC2DA5019
BOOL _DOES_VEHICLE_HAVE_DOOR(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A80EF0",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(vehicle, doorIndex) -> bool: component 144f1bf10 list (+0x24/+0x30) lookup 1451f88f0 by index != 0; every call site tests a door index before _IS_VEHICLE_DOOR_BROKEN and the door angle 0x098A5D55219FEBD4, and 1/3 before TASK_ENTER_VEHICLE; handler just before DOES_VEHICLE_HAVE_ROOF"
}
```
