---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _SET_ENTITY_OWNER

```c
// 0x0E710EB3F36CCAC4
void _SET_ENTITY_OWNER(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C14A40",
 "calls": 518,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(Entity, struct*) -> void: struct +8 owner entity handle, +0x18 kind (1/4), +0x1C flags, +0x20 team hash (0x072B3FF4/0xD058819F or player value), +0x30 minutes*60; scripts fill it with PLAYER_PED_ID then call SET_VEHICLE_HAS_BEEN_OWNED_BY_PLAYER, or set kind 4 before TASK_WARP_PED_INTO_VEHICLE; bracket ONLY_DAMAGED_BY_RELATIONSHIP_GROUP..PROOFS"
}
```
