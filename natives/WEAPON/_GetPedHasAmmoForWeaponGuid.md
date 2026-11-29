---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_PED_HAS_AMMO_FOR_WEAPON_GUID

```c
// 0xD1850149DD0BAE01
BOOL _GET_PED_HAS_AMMO_FOR_WEAPON_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A85090",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_PED_HAS_AMMO_FOR_WEAPON_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &System.Guid) -> bool: ped inventory 1450ab0d0, 1410ff7b0 reads the guid into a weapon reference, finds it in the inventory map and returns 141614b50 (+0x190 ammo state, ammo kind +0x30 1/2); scripts skip a weapon group when it is false"
}
```
