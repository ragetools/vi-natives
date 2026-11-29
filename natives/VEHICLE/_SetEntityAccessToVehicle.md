---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_ENTITY_ACCESS_TO_VEHICLE

```c
// 0xCCCFF4730001EA4B
void _SET_ENTITY_ACCESS_TO_VEHICLE(Entity p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8C180",
 "calls": 496,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_ENTITY_ACCESS_TO_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, entity, int) ensures component 0x3000A (FUN_144dc4490), FUN_144dc43e0 adds or updates {entity id, value, priority 2} in the per-entity list +0x3C04; values 1..10 match lock statuses; sorts REQUEST_WEAPON_HIGH_DETAIL_MODEL..SET_PED_DROPS_INVENTORY_WEAPON; no list name fits"
}
```
