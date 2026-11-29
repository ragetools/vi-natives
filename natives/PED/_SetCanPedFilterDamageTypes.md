---
ns: PED
confidence: rage.tools estimate low
---
## _SET_CAN_PED_FILTER_DAMAGE_TYPES

```c
// 0x88C196C67D49FB05
void _SET_CAN_PED_FILTER_DAMAGE_TYPES(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDD250",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_CAN_PED_FILTER_DAMAGE_TYPES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): FUN_144bdd6b0 -> damage-modifier record (FUN_144bdd5b0) +0x1c8 = b, the enable byte after the 32-bit mask 0x97A0 sets; scripts toggle it with config flags and clear it with 0x84A3(ped,0); bracket SET_AI_MELEE_WEAPON_DAMAGE_MODIFIER < x < 0x97A0 < _SET_CURRENT_DEFENSE_AGAINST_PLAYERS_MODIFIER; meaning a guess"
}
```
