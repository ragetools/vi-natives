---
ns: VEHICLE
aliases: ["GET_VEHICLE_ACCELERATION", "_GET_VEHICLE_AXIS_EXTENT"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_BASE_ARM_POSITION

```c
// 0xD4D958DC886674C1
float _GET_VEHICLE_BASE_ARM_POSITION(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A860E0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_BASE_ARM_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "CVehicle, index<3 -> child component of type 3, joint entry (shared with digger arm/tow arm/articulated joint limits) +0x34 float, else FLT_MAX; scripts read axis 0 after setting pickup rope length.",
 "scripthook_vi_guess": "GET_VEHICLE_ACCELERATION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
