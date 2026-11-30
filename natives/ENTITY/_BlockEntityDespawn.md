---
ns: ENTITY
confidence: rage.tools estimate low
---
## _BLOCK_ENTITY_DESPAWN

```c
// 0x6B50ABCAE5A23505
void _BLOCK_ENTITY_DESPAWN(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC6DC0",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_BLOCK_ENTITY_DESPAWN",
 "estimate_confidence": "low",
 "estimate_evidence": "per entity type sets flags (object +0x20 bit 52, ped component +0xE40 bit 8, entity +0x180 bit 5) and adds/removes the entity in a global list; scripts set 1 on placed compound peds before _TASK_USE_SCHEDULE"
}
```
