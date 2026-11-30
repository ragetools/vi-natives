---
ns: PLAYER
aliases: ["_RESET_PLAYER_CAMERA_OVERRIDE"]
confidence: rage.tools estimate low
---
## _RESET_PLAYER_FORCE_SPECIAL_ABILITY

```c
// 0xEB7F0F5F5731E5B8
void _RESET_PLAYER_FORCE_SPECIAL_ABILITY();
```

## Research
```json
{
 "rva": "0x04505B70",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_PLAYER_FORCE_SPECIAL_ABILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(): clears byte +4 of the local player sub-object returned by a 12-native getter; called in cleanup after DEACTIVATE_GOAL_CONTEXT and vehicle resets; noun guessed"
}
```
