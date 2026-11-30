---
ns: TASK
aliases: ["_TASK_FORCE_FIRE_AT_ENTITY_WHILE_AIMING"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_FORCE_SHOOT_AT_ENTITY_WHILE_AIMING

```c
// 0xCE08AD99DBE913D0
void _TASK_FORCE_SHOOT_AT_ENTITY_WHILE_AIMING(Ped p0, Entity target, int duration, int firingPattern, BOOL p4);
```

## Parameters
* **p0**:
* **target**:
* **duration**:
* **firingPattern**:
* **p4**:

## Research
```json
{
 "rva": "0x044C5A50",
 "calls": 11,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "FUN_1444e77e0: finds aiming task 0x152 and forces fire at an entity; scripts pass firing_pattern hashes while _IS_PED_AIMING; RDR2 _TASK_FORCE_FIRE_AT_ENTITY_WHILE_AIMING signature, but FIRE cannot sort here",
 "estimate": "TASK::_TASK_FORCE_SHOOT_AT_ENTITY_WHILE_AIMING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, entity, int ms, int, bool) is RDR2 _TASK_FORCE_FIRE_AT_ENTITY_WHILE_AIMING's signature exactly; FUN_1444e77e0 finds task 0x152 on the ped and drives it; the RDR2 word FIRE cannot sort after TASK_FORCE_MOTION_STATE, so SHOOT is a guess"
}
```
