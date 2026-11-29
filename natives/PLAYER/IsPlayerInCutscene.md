---
ns: PLAYER
confidence: rage.tools estimate low
---
## IS_PLAYER_IN_CUTSCENE

```c
// 0x07A98578D6B1A671
BOOL IS_PLAYER_IN_CUTSCENE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04503200",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::IS_PLAYER_IN_CUTSCENE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player) -> bool: FUN_1445159e0 -> FUN_1451ac320(player ped id): ped component +0x650 task lookups FUN_144f3ea40(.., 0x10) and (.., 0x9c) with FUN_1402eaf70; GTA V name (player) sorts between IS_PLAYER_FREE_FOR_AMBIENT_TASK and IS_PLAYER_PLAYING and is untaken; that the two task types are cutscene tasks is not shown"
}
```
