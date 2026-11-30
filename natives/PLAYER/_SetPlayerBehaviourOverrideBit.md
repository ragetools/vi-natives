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
 "estimate_evidence": "FUN_144510ec0: local player record (shared with _RESET_SPECIAL_ABILITY_MULTIPLIER) byte +5 bit 4 = arg 1; when arg 2 is set aborts a state-2 task on the player's vehicle; scripts call (1,1) in missions, (0,0) at cleanup"
}
```
