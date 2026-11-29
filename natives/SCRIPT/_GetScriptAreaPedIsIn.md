---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_AREA_PED_IS_IN

```c
// 0x916768C5DC5526AD
unsigned int _GET_SCRIPT_AREA_PED_IS_IN(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04469380",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "1416f4d30: ped component (144efb270 on ped+0x9c), bool walks to the parent (+0x158, 144efb2c0), returns record +0x184; the result feeds _GET_CLOSEST_POINT_IN_SCRIPT_AREA and is compared with the site hashes passed to 3666"
}
```
