---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESTORE_PLAYER_TARGETING_RANGE

```c
// 0xE5D63792B56C6889
void _RESTORE_PLAYER_TARGETING_RANGE(int p0);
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
 "estimate": "PLAYER::_RESTORE_PLAYER_TARGETING_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> void: FUN_144512dd0 writes -1.0 to +0x1460 of the same +0x10c8 object (FUN_141d14210, next to 0x05A8's FUN_141d14220); called with 0xEE16 in bankheistsetup; field guessed; sorts before _SET_AI_PLAYER_DEFENSE_MODIFIER_AGAINST_AI"
}
```
