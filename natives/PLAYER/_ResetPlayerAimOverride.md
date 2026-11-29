---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESET_PLAYER_AIM_OVERRIDE

```c
// 0x05A8BB5E53B65B80
void _RESET_PLAYER_AIM_OVERRIDE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505B20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_PLAYER_AIM_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> void: FUN_144512f40 writes -1.0 to +0x146c of the player ped component +0x10c8 object (FUN_141d14220); 0xE5D6 resets +0x1460 and 0xEE16 +0x1464/+0x1468 of the same object; scripts call it beside SET_PLAYER_FORCED_AIM and _CLEAR_ALL_SEAT_PREFERENCE_SLOTS; field meaning guessed"
}
```
