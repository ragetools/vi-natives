---
ns: WEAPON
aliases: ["_GET_AMMO_IN_CLIP_BY_INVENTORY_UID"]
confidence: rage.tools exe-behaviour+list
---
## GET_AMMO_IN_CLIP_BY_INVENTORY_UID

```c
// 0x767F0AE99870FF7A
BOOL GET_AMMO_IN_CLIP_BY_INVENTORY_UID(Entity p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A81CC0",
 "calls": 11,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, &ammo, weaponGuid) -> bool: 144ab5220 zeroes *ammo, finds the weapon by guid (held object via 1412e8560, else inventory 140c59a70) and writes the clip count (+0x338 entry +0xc); RDR signature (Ped, int*, Any* guid) matches cell for cell; sorts after _GET_AMMO_COUNT_ and before GET_BEST_PED_SHORTARM_GUID"
}
```
