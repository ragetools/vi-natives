---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_IS_VEHICLE_IN_AIR

```c
// 0x27E7B33B0CC9215F
BOOL _GET_IS_VEHICLE_IN_AIR(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83A20",
 "calls": 39,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_VEHICLE_IN_AIR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool via 1424e4580 (large physics routine, 0xcc8 stack, component 14515d910); call sites only branch on it for the player's vehicle; bracket GET_IS_VEHICLE_ENGINE_RUNNING..0x37092468DD860B52"
}
```
