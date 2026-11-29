---
ns: PROPSET
confidence: rage.tools exe-behaviour
---
## _GET_NUM_VEHICLE_PROP_SETS

```c
// 0xA95B3C2418E398C3
unsigned int _GET_NUM_VEHICLE_PROP_SETS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500920",
 "calls": 16,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "vehicle (FUN_140d35050) with prop-set component FUN_144f516d0 -> returns 8 else 0; 8 is the slot count 0xBEC8 iterates (FUN_14121da50 refuses i >= 8); every call site loops i < result over PROPSET._GET_VEHICLE_PROP_SET(vehicle, i); sorts GET_NUM_MODELS_IN_POPULATION_SET..GET_PARTNER_PED"
}
```
