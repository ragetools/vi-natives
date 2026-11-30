---
ns: WEAPON
aliases: ["_GET_CURRENT_WEAPON_OBJECT_COMPONENTS"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_DEFAULT_AMMO_LIST_FOR_WEAPON_OBJECT

```c
// 0x27977681D72C2E0B
BOOL _GET_DEFAULT_AMMO_LIST_FOR_WEAPON_OBJECT(Object weaponObject, Any* outList);
```

## Parameters
* **weaponObject**:
* **outList**:

## Return value

## Research
```json
{
 "rva": "0x04A82B50",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Object's weapon component -> +0x28 -> +0x28 weapon info; fills the script array with the +0x20 hashes of the list +0x110 (count +0x118), the same list 0x9149E478 copies. Called on GET_CURRENT_PED_WEAPON_ENTITY_INDEX's result. | blind second reading: _GET_DEFAULT_AMMO_FOR_WEAPON_OBJECT"
}
```
