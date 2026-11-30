---
ns: PED
aliases: ["_SET_ENTITY_TARGETING_PROFILE"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_PED_COMBAT_PROFILE

```c
// 0x1484A0E459DAA87E
void _SET_ENTITY_PED_COMBAT_PROFILE(Ped p0, int p1);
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
 "estimate": "PED::_SET_ENTITY_PED_COMBAT_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "ped combat component (0x1452da260) +0x1828 = hash; scripts pass 0x683AE888/0x6D7011E1 beside _SET_PED_ACCURACY_PROFILE and SET_PED_TO_PLAYER_WEAPON_DAMAGE_MODIFIER on enemies. Noun guessed; window forces SetEntity.. ordering."
}
```
