---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _REPAIR_VEHICLE_SUBSYSTEMS

```c
// 0x0FD5071A3B9FCF98
void _REPAIR_VEHICLE_SUBSYSTEMS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D510",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_REPAIR_VEHICLE_SUBSYSTEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> 1416934b0 component (144f80af0 +0x170) -> 14380e060: resets a child (1438e9f30 0.0, 1438eba20 1), writes 1.0,1.0 at component 144e98ba0 +0x4c and updates +0xe0; called with CLEAR_ENTITY_LAST_DAMAGE_ENTITY in introboatchase; reading it as repair is a guess"
}
```
