---
ns: ENTITY
aliases: ["_RESET_LOD_DIST_FOR_ENTITY"]
confidence: rage.tools estimate low
---
## _RESET_LOCK_ON_DATA_FOR_ENTITY

```c
// 0x75EDE2B7C4BC2672
void _RESET_LOCK_ON_DATA_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11E20",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_RESET_LOCK_ON_DATA_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity): for vehicle/ped/object (type 2..4) zeroes the 16 bytes +0x70 of the targetting component (SharedBy34 _SET_ENTITY_TARGETTABLE / SET_PLAYER_TARGETING_MODE). Scripts call it on a perschar ped; the cleared field is unnamed."
}
```
