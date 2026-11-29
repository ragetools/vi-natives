---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DOES_VEHICLE_HAVE_ANY_VISIBLE_DAMAGE

```c
// 0xEF99580478F91280
BOOL _DOES_VEHICLE_HAVE_ANY_VISIBLE_DAMAGE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A80E90",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_DOES_VEHICLE_HAVE_ANY_VISIBLE_DAMAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: builds a query (kind 4, radius FLT_MAX, index -1) about the vehicle and returns 1400032b0; a script sums it with 0xF6EE, 0x2119 and _GET_VEHICLE_PERMANENT_DEFORMATION into a damage score and elsewhere requires it false with three 0x2b78 damage floats <= 0.1; bracket 0x1A15 (DOES_VEHICLE_HAVE_ANY_TAG) .. _DOES_VEHICLE_HAVE_DOOR"
}
```
