---
ns: PLAYER
aliases: ["_RESTORE_PLAYER_TARGETING_DISTANCES"]
confidence: rage.tools estimate low
---
## _RESET_SCRIPTED_PLAYER_MOVE_BLEND_RATIO_RANGE

```c
// 0xEE166C178BAE6C3F
void _RESET_SCRIPTED_PLAYER_MOVE_BLEND_RATIO_RANGE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505D50",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_SCRIPTED_PLAYER_MOVE_BLEND_RATIO_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "(player): writes (-1.0, -1.0) to +0x1464/+0x1468 of the player-info +0x10C8 object (siblings 0x05A8 +0x146C, 0xE5D6 +0x1460); bankheistsetup calls it in cleanup with 0xE5D6 and _RESET_SPECIAL_ABILITY_MULTIPLIER; noun guessed"
}
```
