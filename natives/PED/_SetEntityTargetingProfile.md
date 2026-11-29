---
ns: PED
confidence: rage.tools estimate low
---
## _SET_ENTITY_TARGETING_PROFILE

```c
// 0x1484A0E459DAA87E
void _SET_ENTITY_TARGETING_PROFILE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7330",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_ENTITY_TARGETING_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> void: ped combat component (1452da260, id 0x2000f) +0x1828 = hash; scripts pass 0x683AE888/0x6D7011E1 next to _SET_PED_ACCURACY_PROFILE and SET_PED_TO_PLAYER_WEAPON_DAMAGE_MODIFIER; the bracket (after _SET_ENTITY_COORDS_NO_OFFSET_DEFERRED, before SET_FAR_DRAW_VEHICLES) forbids a PED_ name"
}
```
