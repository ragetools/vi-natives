---
ns: PED
aliases: ["RESET_AI_WEAPON_DAMAGE_MODIFIER"]
confidence: rage.tools exe-behaviour
---
## _RESET_TOTAL_PED_DAMAGE_FROM_AI

```c
// 0xE6FAEF125DAE0161
void _RESET_TOTAL_PED_DAMAGE_FROM_AI(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDD190",
 "calls": 137,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Handler resolves a CPed and calls 144bdd6e0, which writes 1.0f to the float FUN_144bdd700(ped) returns (ped+0x9c record +0x110); _GET_TOTAL_PED_DAMAGE_FROM_AI reads the same float through 144bdd700 (default 1.0) and _SET_TOTAL_PED_DAMAGE_FROM_AI writes it; scripts call it right before _SET_ACCURACY_AGAINST_LOCAL_PLAYER_MODIFIER(ped,1.0) when undoing modifiers; sorts between RESET_AI_MELEE_WEAPON_D",
 "scripthook_vi_guess": "RESET_AI_WEAPON_DAMAGE_MODIFIER",
 "scripthook_vi_confidence": "inferred-medium"
}
```
