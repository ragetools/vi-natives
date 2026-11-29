---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_AMMO_TYPES_FOR_PED_WEAPON

```c
// 0x71442C4A7E303719
Any _GET_AMMO_TYPES_FOR_PED_WEAPON(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A81D50",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_AMMO_TYPES_FOR_PED_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> int[]: 144ab49f0 uses the ped inventory component 1450ab0d0 and the weapon item table DAT_14a922f80 to build an array; scripts loop it into GET_PED_AMMO_BY_TYPE(ped, ...) to see whether the ped has ammo; bracket GET_AMMO_IN_CLIP_BY_INVENTORY_UID..0xCAFA"
}
```
