---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _ENABLE_VEHICLE_PART_BREAKING

```c
// 0x017A5FD5D6677F0C
void _ENABLE_VEHICLE_PART_BREAKING(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x02B78BA0",
 "calls": 24,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "same path as 0xF4CD (component 0x15, part list +0x14c, FUN_1414498f0) but writes entry+0x18 = 1; used in the else branch with SET_DOOR_ALLOWED_TO_BE_BROKEN_OFF(..,1) and SET_VEHICLE_STRONG(0); DISABLE < ENABLE matches handler order"
}
```
