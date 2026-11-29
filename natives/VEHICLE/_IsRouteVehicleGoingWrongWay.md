---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_ROUTE_VEHICLE_GOING_WRONG_WAY

```c
// 0xD8BAC4EDE0891D4C
BOOL _IS_ROUTE_VEHICLE_GOING_WRONG_WAY(Entity p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A895F0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_ROUTE_VEHICLE_GOING_WRONG_WAY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, &bool, &bool) -> route/rubber-band table DAT_14a4b9c58 entry of the vehicle (141378970, stride 0x88) -> 142e49940: velocity (vfunc +0x470) dot route segment direction (+0x138 index, +0x50) < 0 sets the outs, the second also needs speed^2 > 0.25; vehicleracing plays a line when the first out is set"
}
```
