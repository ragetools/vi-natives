---
ns: VEHICLE
aliases: ["_IS_VEHICLE_GROUNDED"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_GRAPHICS_READY

```c
// 0x070E39257F4E0EF0
BOOL _IS_VEHICLE_GRAPHICS_READY(Vehicle p0);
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
 "estimate": "VEHICLE::_IS_VEHICLE_GRAPHICS_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "Component 0x1E flag +0x4fc must be 0, physics/stream component 144e34680 active (145038660 +0xd9 under lock), then +0x4b0 == +0x4b4; scripts wait on it with 0x2A7D before HAS_COLLISION_LOADED_AROUND_ENTITY and SET_VEHICLE_ON_GROUND_PROPERLY."
}
```
