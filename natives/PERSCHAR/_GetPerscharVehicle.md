---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _GET_PERSCHAR_VEHICLE

```c
// 0x082EBA7007218EAB
Entity _GET_PERSCHAR_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE1E0",
 "calls": 32,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "perschar handle -> entity handle of record +0xb0 (FUN_1407dddb0, FUN_140445690); scripts use it with IS_VEHICLE_DRIVEABLE, SET_VEHICLE_DOORS_LOCKED, DELETE_VEHICLE; sorts before GET_RELATIONSHIP_BETWEEN_PEDS"
}
```
