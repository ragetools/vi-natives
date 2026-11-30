---
ns: VEHICLE
aliases: ["SET_SPECIAL_FLIGHT_MODE_RATIO"]
confidence: rage.tools estimate low
---
## _ADD_ENTITY_CLEARANCE_RADIUS

```c
// 0x097595D7B800F25D
void _ADD_ENTITY_CLEARANCE_RADIUS(Vehicle p0, float p1);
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
 "estimate_evidence": "(entity, float >= 0) -> 144abe0c0 -> 144a5f450(entity id, float, 0) inserts or updates id -> float in global table 14a4b9bf8; scripts pass 2.3..60 for the vehicle a ped uses",
 "scripthook_vi_guess": "SET_SPECIAL_FLIGHT_MODE_RATIO",
 "scripthook_vi_confidence": "inferred-medium"
}
```
