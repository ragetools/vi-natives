---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_STORY_CHARACTER_UNLOCKED

```c
// 0xCEB79E5C9BB2370A
BOOL _IS_STORY_CHARACTER_UNLOCKED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503BE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_STORY_CHARACTER_UNLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash) -> bool: FUN_144515460 returns byte +0x14c of the player-manager character record, the byte 0x7EC277E8 (wave-3 _SET_SWITCH_CHARACTER_AVAILABLE) writes; the one script reads it for _GET_PARTNER_PLAYER_CHARACTER_HASH right after setting it; meaning guessed, must sort after TEMPERAMENT_MEDIUM and before _IS_SWITCH_PARTNER_ACTIVE"
}
```
