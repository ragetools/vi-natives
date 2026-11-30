---
ns: WEAPON
aliases: ["_SET_DEPLOYED_WEAPON_AMMO_IN_CLIP"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_DEPLOYED_WEAPON_AMMO_INDEX

```c
// 0x2EC787B5B6839B3A
BOOL _SET_DEPLOYED_WEAPON_AMMO_INDEX(Object weaponObject, int index);
```

## Parameters
* **weaponObject**:
* **index**:

## Return value

## Research
```json
{
 "rva": "0x04A8EDD0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(weapon object,int)->bool: weapon component of the object, _SET_AMMO_TYPE_FOR_PED_WEAPON_OBJECT-shared fn selects ammo entry n of the weapon's ammo table, returns current index (+0x14) == n; scripts call (obj,0) after setting ammo_sniper.",
 "estimate": "WEAPON::_SET_DEPLOYED_WEAPON_AMMO_IN_CLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weapon object, int) -> bool: object weapon component (14133bbd0 -> 14523f870), 1412e0b90(comp, n, 1), true when +0x14 == n; called with 0 after 0x1EEE sets ammo_sniper on a placed rifle; sorts before 0xDE70 (AMMO_IN_CLIP < AMMO); conflicts with 0xBEDB's _SET_DATABASE_ITEM_FLAGGED after it, so the word DEPLOYED is doubtful"
}
```
