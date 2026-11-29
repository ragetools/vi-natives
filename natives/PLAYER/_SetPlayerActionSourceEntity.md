---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_SOURCE_ENTITY

```c
// 0x6176263D9ADFEB38
void _SET_PLAYER_ACTION_SOURCE_ENTITY(unsigned int p0, Entity p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04507B10",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_SOURCE_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash,entity,int64) -> FUN_144510fd0: FUN_1436d8890(player-action library, hash, entity, hi, lo); callers pass (0x5D040C4D, entity, 0); sorts just before w3 _SET_PLAYER_ACTION_TARGET_ENTITY"
}
```
