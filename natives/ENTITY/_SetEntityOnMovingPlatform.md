---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_ON_MOVING_PLATFORM

```c
// 0x2203B2465619270D
void _SET_ENTITY_ON_MOVING_PLATFORM(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C14920",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_ON_MOVING_PLATFORM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, BOOL): sets bit 11 of +0xec of the dynamic entity (FUN_143c26240); called on peds and a boat prop beside IS_PED_ON_SPECIFIC_VEHICLE and SET_OBJECT_FORCE_VEHICLES_TO_AVOID; name kept from the earlier estimate, meaning of the bit unknown; bracket SET_ENTITY_NOWEAPONDECALS..SET_ENTITY_ONLY_DAMAGED_BY_PLAYER"
}
```
