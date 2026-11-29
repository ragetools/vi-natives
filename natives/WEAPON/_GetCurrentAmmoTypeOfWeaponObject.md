---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_AMMO_TYPE_OF_WEAPON_OBJECT

```c
// 0xE7792AAFEEF5A851
unsigned int _GET_CURRENT_AMMO_TYPE_OF_WEAPON_OBJECT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82720",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(object) -> u32: 14133bb70 resolves a CObject, reads weapon component 144eaa5a0 +0x14 (index) and +0x28 (weapon info), and 141154cf0 returns the ammo hash at +0x110[index] +0x20; scripts pass GET_CURRENT_PED_WEAPON_ENTITY_INDEX results and feed it to ammo natives; bracket ..0x5F92..GET_CURRENT_PED_VEHICLE_WEAPON"
}
```
