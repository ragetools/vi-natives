---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _ADD_PED_STAY_OUT_AREA

```c
// 0x439346CDFF90167A
int _ADD_PED_STAY_OUT_AREA(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC64B0",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, script area id) -> 0: FUN_144bef7a0 adds the id to the 8 slots +0x58..+0x74 of component FUN_144dd79f0 (FUN_143c972f0), the component _ADD_PED_STAY_OUT_VOLUME (next handler, FUN_145b6c7b0) uses; ids from 0x2C024B662D58A645; AREA < VOLUME"
}
```
