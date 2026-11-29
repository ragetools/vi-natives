---
ns: WEAPON
confidence: rage.tools estimate low
---
## _SET_ENTITY_WEAPON_STORAGE

```c
// 0xFC28595CA0088AF6
BOOL _SET_ENTITY_WEAPON_STORAGE(Entity p0, Entity p1, Any* p2);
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
 "estimate_evidence": "confidence:low: (ped, entity, array of weapon records {hash f_8, Guid f_C, f_1C, f_20}) -> bool: FUN_1444ef440 requires a ped (type 3) with inventory (FUN_144da28f0, FUN_1450e1520), a non-vehicle target or a vehicle passing FUN_1410f1f00, then walks the records; one call in gamemodes after collecting the player's weapons into the records and SET_CURRENT_PED_WEAPON_BY_GUID; meaning a guess"
}
```
