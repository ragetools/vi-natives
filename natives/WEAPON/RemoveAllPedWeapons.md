---
ns: WEAPON
confidence: rage.tools estimate medium
---
## REMOVE_ALL_PED_WEAPONS

```c
// 0xB6BD7F776A5B4AEC
void REMOVE_ALL_PED_WEAPONS(Entity p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8BE80",
 "calls": 21,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "WEAPON::REMOVE_ALL_PED_WEAPONS",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among MAKE_PED_DROP_WEAPON_BY_GUID < MAKE_PED_DROP_WEAPON < MAKE_PED_RELOAD < MODIFY_VEHICLE_TOP_SPEED < REMOVE_ALL_PED_WEAPONS < MODIFY_VOLUME_LOCK_LOCATION < REMOVE_PED_WEAPONS_OF_TYPE < REQUEST_WEAPON_HIGH_DETAIL_MODEL < SET_OVERRIDE_VEHICLE_MAX_SPEED; "
}
```
