---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _IS_VEHICLE_GOING_BACKWARDS

```c
// 0x065EEE33E7F82B83
BOOL _IS_VEHICLE_GOING_BACKWARDS(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A0A0",
 "calls": 48,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle -> 144fe3840: script override bits at +0x5c8, else true when speed is above a threshold and velocity . forward < 0; callers break out when moving at >= 2 m/s and this is false"
}
```
