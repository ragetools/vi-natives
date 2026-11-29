---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_STANDALONE_ACTION_ENTITY

```c
// 0x5C2CB31B3FF34ADB
Entity _GET_STANDALONE_ACTION_ENTITY();
```

## Return value

## Research
```json
{
 "rva": "0x04501E10",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_STANDALONE_ACTION_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> entity: FUN_144516560 resolves handle DAT_14a9b3e18 (player action library) +0x1bc4 in pool DAT_14abbe2e8 and writes it out (FUN_1402a6520); the one call site sits among item-database and unarmed-weapon calls; what +0x1bc4 holds is unknown"
}
```
