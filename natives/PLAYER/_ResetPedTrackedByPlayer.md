---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESET_PED_TRACKED_BY_PLAYER

```c
// 0xA99AE56F6F8C13AB
void _RESET_PED_TRACKED_BY_PLAYER(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04505A10",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_PED_TRACKED_BY_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, ped): FUN_144513000 resolves the ped (CPed 0x94821659) and the player-info component (FUN_144da6540) +0x1098 map, FUN_14223bb30 removes the ped's entry (keyed by its pool handle) from it; scripts call it after TASK_HANDS_UP / _DISABLE_PED_AMBIENT_REACTIONS(ped,0) when releasing a ped; what the map tracks is unknown; RESET_PE < RESET_PLAYER_INPUT_GAIT"
}
```
