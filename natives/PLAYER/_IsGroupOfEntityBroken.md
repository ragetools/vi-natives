---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_GROUP_OF_ENTITY_BROKEN

```c
// 0x6289CDECA0F87635
BOOL _IS_GROUP_OF_ENTITY_BROKEN(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502C70",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_GROUP_OF_ENTITY_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bone index) -> bool: FUN_144515c30 resolves the entity, FUN_14450d4a0 accepts it, FUN_144e25460 gets the fragment part record (FUN_144e25680) and returns its flag byte (+0x20, FUN_144e25bc0); called with GET_ENTITY_BONE_INDEX_BY_NAME; no player is involved, so the estimate IS_PLAYER_AIMING_AT_ENTITY_BONE is wrong"
}
```
