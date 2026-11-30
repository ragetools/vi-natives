---
ns: VEHICLE
confidence: rage.tools exe-behaviour
---
## _IS_VEHICLE_HANDBRAKE_ON

```c
// 0x2BDACD959D4223F0
BOOL _IS_VEHICLE_HANDBRAKE_ON(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A160",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle -> component 144ec2d10 control value keyed joaat(\"handbrake\") 0x281e61a5 (144fcf9d0) > 0; scripts call SET_VEHICLE_HANDBRAKE(1) when false and STOP_BRINGING_VEHICLE_TO_HALT; HANDBRAKE < HIGH_DETAIL"
}
```
