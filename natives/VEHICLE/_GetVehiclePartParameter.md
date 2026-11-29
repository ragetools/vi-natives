---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_PART_PARAMETER

```c
// 0x3A3276E85EA2736E
Any _GET_VEHICLE_PART_PARAMETER(Entity p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x02B78EA0",
 "calls": 21,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(veh, part or group hash, param hash) -> boxed value; table DAT_14a020cd8 by param, FUN_144fb4770/FUN_1456ac830 lookup; scripts read ->f_8 and write it back scaled through _SET_VEHICLE_PART_PARAMETER(veh, part, same param, box(v*0.25)): the getter of that setter"
}
```
