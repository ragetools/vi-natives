---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_BEHAVIOUR_OVERRIDE_BIT

```c
// 0xDE8BEF85898FC871
void _SET_PLAYER_BEHAVIOUR_OVERRIDE_BIT(BOOL p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507BD0",
 "calls": 78,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_BEHAVIOUR_OVERRIDE_BIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool, bool) -> FUN_144510ec0: local player record FUN_144510e60 (component FUN_144da6540 of DAT_14ab56e38, +0x10a0 then +0x46d0) byte +5 bit 4 = arg 1; when arg 2 is set and the player's current vehicle object (+0x898) has state +0x2d4 == 2, calls FUN_144a11c30 on it; same record as 0x54A7; 78 calls, (1,1) and (0,1); meaning unknown; sorts before SET_PLAYER_CAN_LEAVE_PARACHUTE_SMO"
}
```
