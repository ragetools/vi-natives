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
 "estimate_evidence": "player-info +0x10c0 subobject: stores two bytes of params at +0x6b9/+0x6b8 and sets the entity as its target (null entity clears); script passes a player ped's entity and a 2-byte struct before SET_PED_MAX_MOVE_BLEND_RATIO"
}
```
