---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_ROUTE_VEHICLE_GOING_WRONG_WAY

```c
// 0xD8BAC4EDE0891D4C
BOOL _IS_ROUTE_VEHICLE_GOING_WRONG_WAY(Vehicle p0, Any outMovingFast, Any outReversing);
```

## Parameters
* **p0**:
* **outMovingFast**:
* **outReversing**:

## Return value

## Research
```json
{
 "rva": "0x04A895F0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Route table entry of the vehicle (141378970): velocity (vfunc +0x470) dot route segment direction (+0x138, stride 0x60) < 0 and not reversing -> true; out1 = speed^2 > 0.25, out2 = reversing against route. Called in vehicleracing on the player's vehicle. | third blind reading agrees: _IS_RACE_VEHICLE_GOING_WRONG_WAY"
}
```
