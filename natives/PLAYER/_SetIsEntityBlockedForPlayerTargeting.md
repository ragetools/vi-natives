---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_IS_ENTITY_BLOCKED_FOR_PLAYER_TARGETING

```c
// 0x4FBF328F0E1881D9
void _SET_IS_ENTITY_BLOCKED_FOR_PLAYER_TARGETING(int p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045064C0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_IS_ENTITY_BLOCKED_FOR_PLAYER_TARGETING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player,entity,bool) -> FUN_14594c9e0: same +0x10e8 subobject, second list (FUN_14594cb30/ca60 add, FUN_14286cab0 remove); shared calls both on the same entity"
}
```
