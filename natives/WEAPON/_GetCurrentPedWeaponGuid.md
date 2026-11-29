---
ns: WEAPON
confidence: rage.tools exe-behaviour
---
## _GET_CURRENT_PED_WEAPON_GUID

```c
// 0xC498B5E24B6DE1D7
BOOL _GET_CURRENT_PED_WEAPON_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A828E0",
 "calls": 29,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, &guid) -> bool: weapon component 1450e1520, copies the guid at +0x88 (empty DAT_14abb6900 when none) and returns whether it is set; callers pass the result to _REMOVE_WEAPON_FROM_PED_BY_GUID; the bracket GET_CURRENT_PED_WEAPON_ENTITY_INDEX..GET_CURRENT_PED_WEAPON leaves GET_CURRENT_PED_WEAPON_[F-Z]"
}
```
