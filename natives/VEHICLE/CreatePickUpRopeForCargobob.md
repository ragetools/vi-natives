---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list
---
## CREATE_PICK_UP_ROPE_FOR_CARGOBOB

```c
// 0x47C77FC1BD0B5A74
void CREATE_PICK_UP_ROPE_FOR_CARGOBOB(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80140",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(heli, int): 144ab9d60 requires type byte +0xfa 5..6 (helicopter) and the same model test 1401913f0 as ATTACH_ENTITY_TO_CARGOBOB, then 14388ced0(id); the script calls it right after CONTROL_LANDING_GEAR(heli, 3); GTA V (Vehicle cargobob, int state), sorts between _CREATE_ANTI_GRIEF_VOLUME and _CREATE_SPEED_VOLUME where no other list name fits"
}
```
