---
ns: WEAPON
aliases: ["_HIDE_PED_WEAPONS"]
confidence: rage.tools exe-ghidra-medium
---
## _HIDE_PED_EQUIPPED_WEAPONS

```c
// 0x21C39C1303337791
void _HIDE_PED_EQUIPPED_WEAPONS(Ped p0, int p1, BOOL immediately);
```

## Parameters
* **p0**:
* **p1**:
* **immediately**:

## Research
```json
{
 "rva": "0x04A885A0",
 "calls": 1397,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "CPed weapon manager 1450e1520 -> 141a899a0 holster request (mode 2, or 0 with the bool); 1397 calls; community _HIDE_PED_WEAPONS sorts after HIDE_PED_WEAPON_FOR_SCRIPTED_CUTSCENE, so another word",
 "estimate": "WEAPON::_HIDE_PED_WEAPONS",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among HAS_PED_GOT_WEAPON < HAS_TRAIN_LOADED < HAS_VEHICLE_ASSET_LOADED < HAS_VEHICLE_GOT_PROJECTILE_ATTACHED < HIDE_PED_WEAPONS < HIDE_PED_WEAPON_FOR_SCRIPTED_CUTSCENE < INSTANTLY_FILL_VEHICLE_POPULATION < IS_AMMO_VALID < IS_BIG_VEHICLE; "
}
```
