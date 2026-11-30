---
ns: WEAPON
confidence: rage.tools estimate low
---
## _SET_ENTITY_WEAPON_STORAGE

```c
// 0xFC28595CA0088AF6
BOOL _SET_ENTITY_WEAPON_STORAGE(Entity p0, Entity p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044C2650",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "WEAPON::_SET_ENTITY_WEAPON_STORAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "Requires a ped with an inventory and a non-vehicle target entity; reads an array of weapon records (hash, guid, two fields) and returns success; reaches REQUEST_WEAPON_HIGH_DETAIL_MODEL helpers; one gamemodes call with playerPed, a stored entity and an array"
}
```
