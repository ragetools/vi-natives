---
ns: WEAPON
confidence: rage.tools estimate medium
---
## _HIDE_PED_WEAPONS

```c
// 0x21C39C1303337791
void _HIDE_PED_WEAPONS(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A885A0",
 "calls": 1397,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "WEAPON::_HIDE_PED_WEAPONS",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among HAS_PED_GOT_WEAPON < HAS_TRAIN_LOADED < HAS_VEHICLE_ASSET_LOADED < HAS_VEHICLE_GOT_PROJECTILE_ATTACHED < HIDE_PED_WEAPONS < HIDE_PED_WEAPON_FOR_SCRIPTED_CUTSCENE < INSTANTLY_FILL_VEHICLE_POPULATION < IS_AMMO_VALID < IS_BIG_VEHICLE; "
}
```
