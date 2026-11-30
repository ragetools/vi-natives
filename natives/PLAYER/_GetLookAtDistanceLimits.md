---
ns: PLAYER
aliases: ["GET_NPC_TAG_DRAW_DISTANCE"]
confidence: rage.tools estimate low
---
## _GET_LOOK_AT_DISTANCE_LIMITS

```c
// 0x3531BD2E5850AD1F
float _GET_LOOK_AT_DISTANCE_LIMITS();
```

## Return value

## Research
```json
{
 "rva": "0x044FFFD0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOOK_AT_DISTANCE_LIMITS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517860: action library DAT_14a9b3e18 component 0x047008ED, returns the two packed floats at +0x990 (zero when absent); gamemodes treats both zero as unset and returns -1; meaning of the pair is a guess"
}
```
