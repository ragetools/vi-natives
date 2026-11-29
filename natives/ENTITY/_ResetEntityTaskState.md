---
ns: ENTITY
confidence: rage.tools estimate low
---
## _RESET_ENTITY_TASK_STATE

```c
// 0x12066AC5987D965F
BOOL _RESET_ENTITY_TASK_STATE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044C2470",
 "calls": 24,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_RESET_ENTITY_TASK_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f1bb0(entity, hash, bool) -> bool: CDynamicEntity, +0x158/+0x3a4 of FUN_140e34740, FUN_142f78ac0(DAT_14ab7f650), tail FUN_142fca200; scripts call (playerPed, 0, 1) in cleanup paths; meaning unclear; must sort in (REQUEST_STREAMED_TXD, RESET_MINIMAP_FOW)"
}
```
