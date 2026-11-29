---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNASSIGN_PLAYER_ACTION_TARGET_ENTITY

```c
// 0xA3F8F2105652CAD0
void _UNASSIGN_PLAYER_ACTION_TARGET_ENTITY(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FD550",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_UNASSIGN_PLAYER_ACTION_TARGET_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, entity): FUN_1436d6c50 walks the library list +0x7C00 (count +0x7BFC) and erases the entry for (hash, entity); same hash 0xF0A64772 as 0x9CC3's targets, also 0x35BF351F, 0x3D2C2C78"
}
```
