---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_IN_USE_PLAYER_CHARACTER

```c
// 0xBEBA30120A24985E
BOOL _IS_IN_USE_PLAYER_CHARACTER(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502DA0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_IN_USE_PLAYER_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash) -> bool: FUN_144515b90 finds the player-manager record by character (FUN_141b36c20) and returns byte +0x154; called near _GET_PERSCHAR_PED_INDEX and _IS_PERSISTENT_CHARACTER_DEAD; kept below the shipped _IS_INTERACTION_DISABLED/_IS_INTERACTION_GROUP_VALID"
}
```
