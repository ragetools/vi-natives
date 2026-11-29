---
ns: TASK
confidence: rage.tools estimate low
---
## _UPDATE_PED_TASK_TARGET_ENTITY

```c
// 0x7E9A4699512D1E93
void _UPDATE_PED_TASK_TARGET_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CBC70",
 "calls": 35,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "TASK::_UPDATE_PED_TASK_TARGET_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, entity): same body as 0x2348 (FUN_144dd79f0 component, target struct 0x1466e16e8, FUN_14184cce0 queue +0x14c0) but FUN_141980e20 stores an entity target; scripts pass a ped/object after distance checks; HEADING_TARGET < TARGET_ENTITY keeps handler order"
}
```
