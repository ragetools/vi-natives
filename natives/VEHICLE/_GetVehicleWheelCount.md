---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_WHEEL_COUNT

```c
// 0x3FFEBA819F9FD60A
int _GET_VEHICLE_WHEEL_COUNT(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87440",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> int: wheels component 14515d910 +0x94 (wheel list count, +0x98 array as 0xF6EE reads it); scripts test != 4 and > 0 next to 0x44D7 (wheel traction); must sort after WAYPOINT_TARGET_POINT"
}
```
