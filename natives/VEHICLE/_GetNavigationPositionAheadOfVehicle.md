---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _GET_NAVIGATION_POSITION_AHEAD_OF_VEHICLE

```c
// 0xCD28527820488E8B
Vector3 _GET_NAVIGATION_POSITION_AHEAD_OF_VEHICLE(Vehicle p0, float distance);
```

## Parameters
* **p0**:
* **distance**:

## Return value

## Research
```json
{
 "rva": "0x04A84B20",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "CVehicle route component (144f85630, +0x650) walks the route points until the given distance is consumed and returns that point, else the vehicle position; scripts pass 1.0 and subtract GET_ENTITY_COORDS",
 "estimate": "VEHICLE::_GET_NAVIGATION_POSITION_AHEAD_OF_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CVehicle, float) -> Vector3: 145b06cc0 uses the route component 144f85630 (points +0x118) to find the point at the given distance (141d49310, 144eb7050), else the vehicle position +0x70"
}
```
