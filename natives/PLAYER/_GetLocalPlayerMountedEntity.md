---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_MOUNTED_ENTITY

```c
// 0xBD8101C828AA9FE6
BOOL _GET_LOCAL_PLAYER_MOUNTED_ENTITY(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FFEA0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_MOUNTED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, &entity) -> bool: FUN_144517960: FUN_144f3e9a0(ped,0,-1) object, model flag 0x20 (FUN_1452fecb0), then the +0x10E8 component target (FUN_14501bb00) or the +0x7A0/+0x7C8 handle, FUN_1402a6520 writes it out; clubmeet / clubregularconversation on event 0x7C407083; the reading of the object is a guess"
}
```
