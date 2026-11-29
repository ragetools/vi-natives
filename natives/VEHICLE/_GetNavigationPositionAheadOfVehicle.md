---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_NAVIGATION_POSITION_AHEAD_OF_VEHICLE

```c
// 0xCD28527820488E8B
Entity _GET_NAVIGATION_POSITION_AHEAD_OF_VEHICLE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A84B20",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "VEHICLE::_GET_NAVIGATION_POSITION_AHEAD_OF_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CVehicle, float) -> Vector3: 145b06cc0 uses the route component 144f85630 (points +0x118) to find the point at the given distance (141d49310, 144eb7050), else the vehicle position +0x70"
}
```
