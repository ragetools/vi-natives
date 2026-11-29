---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_IS_ENTITY_BLOCKED_FOR_PLAYER_INTERACTION

```c
// 0xB75562FC1AFDD722
void _SET_IS_ENTITY_BLOCKED_FOR_PLAYER_INTERACTION(int p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04506440",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_IS_ENTITY_BLOCKED_FOR_PLAYER_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player,entity,bool) -> FUN_14594cc90: player-info +0x10e8 subobject; true adds the entity (FUN_14594cde0 + FUN_14594cd10), false removes it (FUN_14286cb80); twin of 0x4FBF328F0E1881D9 on a second list; which system reads the list is not shown"
}
```
