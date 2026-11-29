---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## GET_VEHICLE_LAYOUT_HASH

```c
// 0xB9DE77E58B70307F
unsigned int GET_VEHICLE_LAYOUT_HASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A867F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "GTA V name, untaken, Vehicle -> Hash; 144aabc50: component 144eb3780 +8 -> 144ed5c10/144db62b0 -> +0x10 record -> +8 hash (the name of a layout info sits at +8 as in CVehicleLayoutInfo); script compares it with 0x5633CF1B; INDIVIDUAL_DOOR_LOCK_STATUS < LAYOUT < MAKE_*",
 "scripthook_vi_guess": "GET_VEHICLE_LAYOUT_HASH",
 "scripthook_vi_confidence": "inferred-medium"
}
```
