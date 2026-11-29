---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_PED_EQUIPPED_WEAPON_GUID

```c
// 0x4507AB24F1A1BD0E
void _GET_PED_EQUIPPED_WEAPON_GUID(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A85010",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "WEAPON::_GET_PED_EQUIPPED_WEAPON_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &System.Guid) void: ped weapon manager (144f3a1d0 +0x1410) slot 0 (+0xB8, 140fba6c0), copies its guid (141079700) when both halves are set; _GET_CURRENT_PED_WEAPON_GUID reads 1450e1520 +0x88 instead; between GET_PED_AMMO_TYPE_FROM_WEAPON and GET_PED_IN_VEHICLE_SEAT"
}
```
