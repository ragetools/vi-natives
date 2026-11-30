---
ns: PLAYER
aliases: ["_GET_PLAYER_CURRENT_TARGET_IF_VEHICLE"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_CURRENT_FOCUS_ENTITY

```c
// 0xC60B3730990C83E4
BOOL _GET_PLAYER_CURRENT_FOCUS_ENTITY(int p0, Any* p1);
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
 "estimate": "PLAYER::_GET_PLAYER_CURRENT_FOCUS_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "local player only; FUN_143532c70 fills a target record from player info +0x10c8/+0x10e8 (interaction/lock-on target), validated by FUN_145311e80, pool type 2 entity written to out; gamemodes compares its distance to the player ped > 35"
}
```
