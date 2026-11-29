---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_LOOK_AT_ENTITY

```c
// 0xAC416AA38CE5CC87
void _SET_PLAYER_LOOK_AT_ENTITY(int p0, Entity p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04508070",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_LOOK_AT_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player,entity,&{byte,byte}) -> FUN_1445108a0: player-info +0x10c0 subobject, stores the two bytes at +0x6b9/+0x6b8 and FUN_1440f8080(sub, id, entity, 1); a null entity clears it; one library call"
}
```
