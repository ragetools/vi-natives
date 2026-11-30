---
ns: VEHICLE
aliases: ["GET_VEHICLE_NUM_OF_BROKEN_LOOSEN_PARTS", "_WHEELS_GET_VEHICLE_TRACTION"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_WHEEL_CONDITION

```c
// 0x44D7211106D733B8
float _GET_VEHICLE_WHEEL_CONDITION(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A97BB0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_WHEEL_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "142b89ad0 averages over the wheels component (wheel flags, health, surface) into a 0..1 score; scripts require >= 0.6 beside deformation and engine health, and treat <= 0.05 as stuck.",
 "scripthook_vi_guess": "GET_VEHICLE_NUM_OF_BROKEN_LOOSEN_PARTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
