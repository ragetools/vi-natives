---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UPDATE_PLAYER_ENTITY_EVENT

```c
// 0xB4C04754C63F26C5
void _UPDATE_PLAYER_ENTITY_EVENT(int p0, Vector3 p1, Entity p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x0450AC00",
 "calls": 52,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PLAYER::_UPDATE_PLAYER_ENTITY_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, 2-cell value, entity CEntity, hash) -> FUN_14450cd70 (disassembly): FUN_145e53950, then builds the same event object (vtable 0x1466e4b68, FUN_140a51600) as 0x4D5F and posts it (FUN_143622d30 / FUN_143622b90, FUN_1452e2b10); scripts pass GET_PLAYER_INDEX(), default, a tagged ped, and 0 or 0x6243F89A; sorts _UNREGISTER_STANDALONE_INTERACTION..UPDATE_PLAYER_TELEPORT; guess"
}
```
