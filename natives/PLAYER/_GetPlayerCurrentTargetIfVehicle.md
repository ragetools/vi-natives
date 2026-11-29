---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CURRENT_TARGET_IF_VEHICLE

```c
// 0xC60B3730990C83E4
BOOL _GET_PLAYER_CURRENT_TARGET_IF_VEHICLE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04500AF0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_CURRENT_TARGET_IF_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, &entity) -> bool: FUN_1445173d0 gets the player ped (FUN_1404b0330), fills a target record with FUN_143532c70, checks it (FUN_145311e80) and returns its entity (handle +0x28, pool DAT_14abbe7c0) only when the entity type byte +0x30 == 2 (vehicle); gamemodes drops the target when that vehicle is over 35 m away"
}
```
