---
ns: VEHICLE
aliases: ["_FREEZE_VEHICLE_ON_COLLISION_LOAD"]
confidence: rage.tools estimate low
---
## _FORCE_VEHICLE_WAIT_FOR_COLLISION

```c
// 0x9057E2A16DD88D98
void _FORCE_VEHICLE_WAIT_FOR_COLLISION(Vehicle p0, BOOL p1);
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
 "estimate": "VEHICLE::_FORCE_VEHICLE_WAIT_FOR_COLLISION",
 "estimate_confidence": "low",
 "estimate_evidence": "Atomically sets or clears bit 14 of +0x10 of vehicle component 144da0df0; vehicleracing calls it beside SET_DISABLE_SUPERDUMMY, SET_ENTITY_LOAD_COLLISION_FLAG and FREEZE_ENTITY_POSITION on every race vehicle."
}
```
