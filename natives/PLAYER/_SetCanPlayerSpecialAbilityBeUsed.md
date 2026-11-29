---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_CAN_PLAYER_SPECIAL_ABILITY_BE_USED

```c
// 0x8157FC4FAB4EF884
void _SET_CAN_PLAYER_SPECIAL_ABILITY_BE_USED(int p0, BOOL p1);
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
 "estimate": "PLAYER::_SET_CAN_PLAYER_SPECIAL_ABILITY_BE_USED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player,bool) -> FUN_144512980: player-info +0x100a bit 6 = bool; scripts clear it together with _MODIFY_INFINITE_TRAIL_VISION(0), _SPECIAL_ABILITY_SET_DISABLED and SET_PED_CONFIG_FLAG 519/527"
}
```
