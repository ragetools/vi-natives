---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_PED_STAY_OUT_AREA

```c
// 0x55F58B62FE399A9B
BOOL _REMOVE_PED_STAY_OUT_AREA(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD4530",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, script area id) -> bool: 144be5570: component 144dd79f0 143c973d0 finds the id in slots +0x58..+0x74 and removes it; the next handler _REMOVE_PED_STAY_OUT_VOLUME resolves a volume (1415a98f0) into the same component (143c97230); moneyescort passes VI_GET_SCRIPT_AREA_BY_NAME (0x2C02) ids; pair of _ADD_PED_STAY_OUT_AREA, AREA < VOLUME as in the ADD pair"
}
```
