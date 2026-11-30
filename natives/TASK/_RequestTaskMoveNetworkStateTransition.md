---
ns: TASK
aliases: ["_RESET_ENTITY_TASK_STATE"]
confidence: rage.tools exe-ghidra-medium
---
## _REQUEST_TASK_MOVE_NETWORK_STATE_TRANSITION

```c
// 0x12066AC5987D965F
BOOL _REQUEST_TASK_MOVE_NETWORK_STATE_TRANSITION(Entity p0, Hash state, BOOL force);
```

## Parameters
* **p0**:
* **state**:
* **force**:

## Return value

## Research
```json
{
 "rva": "0x044C2470",
 "calls": 24,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Entity's network component (140e34740): looks up state by hash (0 = next state), refuses when already current unless force, else stores it at +0x450 and returns TRUE; reaches anim helpers; scripts pass (playerPed, Hash(\"exit\"), 0/1)",
 "estimate": "ENTITY::_RESET_ENTITY_TASK_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f1bb0(entity, hash, bool) -> bool: CDynamicEntity, +0x158/+0x3a4 of FUN_140e34740, FUN_142f78ac0(DAT_14ab7f650), tail FUN_142fca200; scripts call (playerPed, 0, 1) in cleanup paths; meaning unclear; must sort in (REQUEST_STREAMED_TXD, RESET_MINIMAP_FOW)"
}
```
