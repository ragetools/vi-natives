---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FREEZE_VEHICLE_ON_COLLISION_LOAD

```c
// 0x9057E2A16DD88D98
void _FREEZE_VEHICLE_ON_COLLISION_LOAD(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81960",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_FREEZE_VEHICLE_ON_COLLISION_LOAD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) void: sets or clears bit 14 of +0x10 of component 144da0df0 atomically; the race script calls it beside SET_ENTITY_LOAD_COLLISION_FLAG, FREEZE_ENTITY_POSITION and SET_ENTITY_SHOULD_FREEZE_WAITING_ON_COLLISION; the model's estimate"
}
```
