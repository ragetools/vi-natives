---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _DISABLE_VEHICLE_PART_BREAKING

```c
// 0xF4CDF374E3EB9E69
void _DISABLE_VEHICLE_PART_BREAKING(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x02B78B40",
 "calls": 50,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "CVehicle; damage component 0x15 (FUN_145049640, added if missing); part by hash in list +0x14c/+0x150 (FUN_1414498f0); writes entry+0x18 = 0; scripts call it on windscreen 0xD783E250, boot 0xB55E9119, mirror 0xB002715F beside SET_DOOR_ALLOWED_TO_BE_BROKEN_OFF(..,0) and SET_VEHICLE_STRONG(1); 0x017A is the =1 twin at the next handler"
}
```
