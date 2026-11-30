---
ns: PLAYER
aliases: ["_UNASSIGN_PLAYER_ACTION_TARGET_ENTITY"]
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_PLAYER_ACTION_TARGET_ON_ENTITY

```c
// 0xA3F8F2105652CAD0
void _CLEAR_PLAYER_ACTION_TARGET_ON_ENTITY(Hash actionHash, Entity p1);
```

## Parameters
* **actionHash**:
* **p1**:

## Research
```json
{
 "rva": "0x044FD550",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(hash, entity): walks library list +0x7C00 (count +0x7BFC), matches (hash, entity) via FUN_1436d1000, runs the same teardown (d30/6470) as _CLEAR_PLAYER_ACTION_TARGET_AT_COORDS and erases it; entity form of that native",
 "estimate": "PLAYER::_UNASSIGN_PLAYER_ACTION_TARGET_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, entity): FUN_1436d6c50 walks the library list +0x7C00 (count +0x7BFC) and erases the entry for (hash, entity); same hash 0xF0A64772 as 0x9CC3's targets, also 0x35BF351F, 0x3D2C2C78"
}
```
