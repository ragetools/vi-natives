---
ns: PLAYER
aliases: ["_SET_CAN_PLAYER_SPECIAL_ABILITY_BE_USED"]
confidence: rage.tools estimate low
---
## _SET_GAMEPLAY_RESTRICTED_MODE

```c
// 0x8157FC4FAB4EF884
void _SET_GAMEPLAY_RESTRICTED_MODE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506260",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_GAMEPLAY_RESTRICTED_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "(player, bool): player-info +0x100A bit 6 = bool; scripts set it beside _CHAL_DISABLE_ALL_GOALS, PAUSE_CLOCK and SET_PED_CONFIG_FLAG 668; field meaning guessed"
}
```
