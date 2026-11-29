---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_CURRENT_WEAPON_OBJECT_COMPONENTS

```c
// 0x27977681D72C2E0B
BOOL _GET_CURRENT_WEAPON_OBJECT_COMPONENTS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A82B50",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_CURRENT_WEAPON_OBJECT_COMPONENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CObject, &int[]) -> bool: object component 144eaa5a0 ->+0x28->+0x28, 144ab3340 fills the script array with the hashes at +0x20 of the component list +0x110 (count +0x118); the caller passes GET_CURRENT_PED_WEAPON_ENTITY_INDEX; sorts after _GET_CURRENT_VEHICLE_ITEM, before _GET_DEFAULT_AMMO_TYPE_FOR_WEAPON"
}
```
