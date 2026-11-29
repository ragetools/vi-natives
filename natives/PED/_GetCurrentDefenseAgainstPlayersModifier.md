---
ns: PED
confidence: rage.tools exe-behaviour
---
## _GET_CURRENT_DEFENSE_AGAINST_PLAYERS_MODIFIER

```c
// 0x28911C5889C05756
float _GET_CURRENT_DEFENSE_AGAINST_PLAYERS_MODIFIER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BDCF60",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped)->float: FUN_144bdd840 reads +4 of the ped damage-modifier record (FUN_144bdd700 = component 0x20 +0x110; default 1.0), the field _SET_CURRENT_DEFENSE_AGAINST_PLAYERS_MODIFIER writes (FUN_144bdd630, max(v,0) at +4; +0 is TOTAL_PED_DAMAGE_FROM_AI, +8 PED_TO_PLAYER_WEAPON_DAMAGE_MODIFIER); scripts read it (<0.75) and then call that setter with 0.75; starts the G..S damage-modifier block before "
}
```
