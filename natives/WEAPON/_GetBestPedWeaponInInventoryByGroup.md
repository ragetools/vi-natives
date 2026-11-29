---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_BEST_PED_WEAPON_IN_INVENTORY_BY_GROUP

```c
// 0x5BA70317CD6A8746
void _GET_BEST_PED_WEAPON_IN_INVENTORY_BY_GROUP(Entity p0, Any* p1, unsigned int p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A82070",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "WEAPON::_GET_BEST_PED_WEAPON_IN_INVENTORY_BY_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &guid out, groupHash, bool, bool) void: 144ab41d0 -> 142563ab0 and 141079700; the only caller passes PLAYER_PED_ID, an empty guid and group 0x5C4C5883 and keeps the guid; between _GET_BEST_PED_WEAPON_IN_GROUP and _GET_BEST_PED_WEAPON_IN_INVENTORY (X_SUFFIX < X); both bounds are listing-guess names"
}
```
