---
ns: VEHICLE
aliases: ["SET_SPECIAL_FLIGHT_MODE_RATIO"]
confidence: rage.tools estimate low
---
## _ADD_ENTITY_CLEARANCE_RADIUS

```c
// 0x097595D7B800F25D
void _ADD_ENTITY_CLEARANCE_RADIUS(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E2B0",
 "calls": 42,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_ADD_ENTITY_CLEARANCE_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity CEntity, float >= 0) -> FUN_144abe0c0 -> FUN_144a5f450(entity id, float, 0): inserts or updates entity id -> float in the global table DAT_14a4b9bf8 slot 0; values 4..60 on vehicles beside IS_POINT_IN_VOLUME and interior checks; consumer unknown; sorts in the vehicle file between _ACTIVATE_VEHICLE_FLAG_OVERRIDE and ADD_VEHICLE_STUCK_CHECK_WITH_WARP",
 "scripthook_vi_guess": "SET_SPECIAL_FLIGHT_MODE_RATIO",
 "scripthook_vi_confidence": "inferred-medium"
}
```
