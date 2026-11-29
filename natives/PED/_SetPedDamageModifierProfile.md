---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_DAMAGE_MODIFIER_PROFILE

```c
// 0x84A34B66F4F04D1E
void _SET_PED_DAMAGE_MODIFIER_PROFILE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDD3E0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_DAMAGE_MODIFIER_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash): FUN_144bdd610 -> damage-modifier record +0x44 = hash; scripts pass 0x2971702F or 0 (cleanup with 0x88C1(ped,0)); bracket _SET_CURRENT_DEFENSE_AGAINST_PLAYERS_MODIFIER < x < SET_PED_TO_PLAYER_WEAPON_DAMAGE_MODIFIER; noun a guess"
}
```
