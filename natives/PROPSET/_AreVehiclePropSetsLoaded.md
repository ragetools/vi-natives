---
ns: PROPSET
confidence: rage.tools exe-behaviour-medium
---
## _ARE_VEHICLE_PROP_SETS_LOADED

```c
// 0xBEC8F63383D6598D
BOOL _ARE_VEHICLE_PROP_SETS_LOADED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FC910",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "vehicle (FUN_140d35050) -> prop-set component FUN_144f516d0; for slots 0..7 used (FUN_14121da50: +0x80+i*0x70 != 0) requires FUN_143d52780(comp,i,1); true when all are ready; scripts wait on it after attaching peds to a vehicle prop set; ARE_ sorts after ADD_PROP_SET_FOR_VEHICLE"
}
```
