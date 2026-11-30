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
 "estimate_evidence": "Ensures vehicle component 0x3000A then adds/updates {entity, value, priority 2} in its per-entity list; scripts pass lock-state values 1..10 (as SET_VEHICLE_DOORS_LOCKED) per other vehicle/ped; 496 call sites."
}
```
