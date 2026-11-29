---
ns: PED
confidence: rage.tools estimate low
---
## _GET_DIRECTION_FROM_PED_TO_ENTITY

```c
// 0xC2C6F549CEA56D14
float _GET_DIRECTION_FROM_PED_TO_ENTITY(Entity p0, Entity p1, Vector3 p2, BOOL p3);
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
 "rva": "0x04A82D00",
 "calls": 3,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "PED::_GET_DIRECTION_FROM_PED_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped/entity, entity, vector, bool) -> float: 144ab2ab0 resolves a ped (14526e340) and an entity (140350170), inventory 1450ab0d0, checks component +0x10 == 0xD17E2826, then vector differences, squares and a ratio; only the geometry is clear; between _GET_DEFAULT_UNARMED_WEAPON_HASH and GET_DISPLAY_NAME_FROM_VEHICLE_MODEL"
}
```
