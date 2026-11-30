---
ns: PLAYER
aliases: ["_RESTORE_PLAYER_TARGETING_RANGE"]
confidence: rage.tools estimate low
---
## _RESET_SCRIPTED_PLAYER_MOVE_BLEND_RATIO_SCALE

```c
// 0xE5D63792B56C6889
void _RESET_SCRIPTED_PLAYER_MOVE_BLEND_RATIO_SCALE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505DA0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_SCRIPTED_PLAYER_MOVE_BLEND_RATIO_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "(player): writes -1.0 to +0x1460 of the player-info +0x10C8 object; always called just before 0xEE16 in bankheistsetup cleanup; noun guessed"
}
```
