---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_RUN_SPRINT_MULTIPLIERS_FOR_PLAYER

```c
// 0xF876C0378780331F
void _SET_RUN_SPRINT_MULTIPLIERS_FOR_PLAYER(int p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045089A0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_RUN_SPRINT_MULTIPLIERS_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, float, float) -> FUN_14450fd60: player-info component +0x10c8 object +0x1464/+0x1468 = the two floats; 0xEE166C178BAE6C3F resets both to -1; bankheistsetup sets (2.0, 1.5) with 0x3AF1 = 40 while the partner follows; meaning of the pair not proven (the GTA V list name is only a hint, its cells differ)"
}
```
