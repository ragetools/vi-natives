---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-signature-differs
---
## ATTACH_ENTITY_TO_CARGOBOB

```c
// 0xEFC0EC16E9C3227D
void ATTACH_ENTITY_TO_CARGOBOB(Entity p0, Entity p1, Any p2, Vector3 p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A7EE50",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "(heli, entity, int, vector): 144abd270 requires the vehicle type byte +0xfa to be 5..6 (helicopter) and 1401913f0 on its model, the entity type +0x30 == 2, then 14388d450(heli, entity, 0, 0, 0); the call site passes -1 and a vector as GTA V's (cargobob, entity, p2, x, y, z); GTA V name, sorts between ATTACH_CONTAINER_TO_HANDLER_FRAME_WHEN_LINED_UP and _ATTACH_ENTITY_TO_TOW_TRUCK, cells 2+2+1+2 = 7"
}
```
