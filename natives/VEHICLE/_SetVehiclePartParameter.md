---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_PART_PARAMETER

```c
// 0x610E49FFC0081A6C
BOOL _SET_VEHICLE_PART_PARAMETER(Entity p0, unsigned int p1, unsigned int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x02B79600",
 "calls": 162,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(vehicle, partHash or 0, paramHash, boxed value) -> bool: FUN_145ad72b0 resolves the part (FUN_1403dd990), finds paramHash in the definition table DAT_14a020cd8 and assigns the boxed float/bool (FUN_145ad7410); call sites pass box<float>(0.25/0.5/0.75) or box<bool>(1); no bracket"
}
```
