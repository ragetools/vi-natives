---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PLAYER_FOCUSING_ON_PED

```c
// 0x6261B91049114534
BOOL _IS_PLAYER_FOCUSING_ON_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD1FF0",
 "calls": 142,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PLAYER_FOCUSING_ON_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, player): resolves the player's ped, requires interaction flag +0x155&8 and a camera matrix, true if FUN_1427117c0 (view/distance test, 20 m) > 0; after _IS_PERSISTENT_CHARACTER_VALID; name a guess"
}
```
