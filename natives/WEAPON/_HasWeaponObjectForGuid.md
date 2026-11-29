---
ns: WEAPON
confidence: rage.tools estimate low
---
## _HAS_WEAPON_OBJECT_FOR_GUID

```c
// 0xB242861C8F623782
BOOL _HAS_WEAPON_OBJECT_FOR_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A88530",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_HAS_WEAPON_OBJECT_FOR_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CPed, &weapon GUID -> ped weapon component 1450ab0d0, item found by GUID (1410ff7b0), weapon info +0x60/+0x68 entry (class 0x4dd307d3) checked by 1452206a0; callers then fetch an object for the GUID; between HAS_VEHICLE_GOT_PROJECTILE_ATTACHED and HIDE_PED_WEAPON_FOR_SCRIPTED_CUTSCENE"
}
```
