---
ns: PLAYER
aliases: ["_IS_PLAYER_FREE_FOCUSING"]
confidence: rage.tools exe-behaviour-medium
---
## _IS_PLAYER_INTERACTIVE_FOCUSING

```c
// 0xF8F71B7DE5AE4019
BOOL _IS_PLAYER_INTERACTIVE_FOCUSING(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045032B0",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(player) -> bool: FUN_144515940 player ped -> player-info component (FUN_144da6540) +0x10E8 -> FUN_14501bb20(obj,0,1); every call site then reads GET_PLAYER_INTERACTION_TARGET_ENTITY, the RDR2 IS_PLAYER_FREE_FOCUSING pattern, but that list name sorts before IS_PLAYER_FREE_FOR_AMBIENT_TASK (0x45031A0) and is ruled out; noun from this file's interactive-focus family"
}
```
