---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_STEERING_ANGLE

```c
// 0x44C7D18B3358FD04
float _GET_VEHICLE_STEERING_ANGLE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87160",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> float: component 144ec2d10, 1454943e0 reads the value keyed 0x74D5E091 = joaat(\"steering\"); scripts treat abs > 0.1 as turning before SET_VEHICLE_FORWARD_SPEED"
}
```
