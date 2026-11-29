---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_VIEW_FOCUS_ENTITY

```c
// 0xAE02983B35A67F71
void _SET_PLAYER_VIEW_FOCUS_ENTITY(int p0, Entity p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04508620",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_VIEW_FOCUS_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, entity CEntity, struct* params) -> FUN_14450ffd0: player-info component +0x10c0 object; when the entity differs from +0x708 calls FUN_1440f8090(obj, entity, -1.0); copies a 0x28-byte parameter struct (FUN_142837580), +0x6b9 = struct byte +0x22, +0x6b8 = struct byte +0x20, then FUN_142837b90(obj+0x20,...); no decompiled call site; word from the model estimate; sorts after S"
}
```
