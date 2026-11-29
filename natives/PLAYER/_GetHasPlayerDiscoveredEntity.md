---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_HAS_PLAYER_DISCOVERED_ENTITY

```c
// 0x17E941E849DD4541
BOOL _GET_HAS_PLAYER_DISCOVERED_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF880",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_HAS_PLAYER_DISCOVERED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, entity) -> bool: FUN_145857370: same component +0x10E8, membership in list +0xAC/+0xB0; scripts use it for discoverable categories 1, 2 and 4; same list as 0x5592 through a different helper"
}
```
