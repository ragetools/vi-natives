---
ns: WEAPON
confidence: rage.tools estimate low
---
## _CAN_ENABLE_PED_WEAPON_GUID

```c
// 0x78E8893BD9BFBF72
BOOL _CAN_ENABLE_PED_WEAPON_GUID(Entity p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A7F530",
 "calls": 21,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "WEAPON::_CAN_ENABLE_PED_WEAPON_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, weaponGuid, &bool) -> 14255abd0: finds the guid in the ped inventory (1404dd470, 140c59a70) and writes NOT(item+0x60 bit0); 0xD323463F4E179BC7 toggles that same bit (144a998d0) and scripts call it when this returns true; bracket CAN_ANCHOR_BOAT_HERE..CAN_USE_WEAPON_ON_PARACHUTE and before 0x080ED752EDC9FB6E"
}
```
