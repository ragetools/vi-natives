---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_GROUNDED

```c
// 0x070E39257F4E0EF0
BOOL _IS_VEHICLE_GROUNDED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A100",
 "calls": 58,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_GROUNDED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> component 0x1E +0x4fc must be 0, component 144e34680 active (145038660 +0xd9), then +0x4b0 == +0x4b4; scripts wait on it after HAS_COLLISION_LOADED_AROUND_ENTITY"
}
```
