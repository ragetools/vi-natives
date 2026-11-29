---
ns: WEAPON
confidence: rage.tools exe-behaviour+list-medium
---
## GET_MAX_AMMO_BY_TYPE

```c
// 0x8CB2BC12796D1755
BOOL GET_MAX_AMMO_BY_TYPE(Entity p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A84070",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, int* ammo, item key) -> bool: item table DAT_14aae38b8 (sorted by +0x20, loaded +0x19), 141899960 builds the context for the ped and 14149e490 computes max ammo, the routine GET_MAX_AMMO uses after its weapon-hash lookup; the caller sets SET_PED_AMMO_BY_TYPE to the result; the pointer comes before the type, unlike GTA V; sorts GET_MAKE_NAME_FROM_VEHICLE_MODEL..GET_MAX_AMMO_IN_CLIP"
}
```
