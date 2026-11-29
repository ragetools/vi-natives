---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_RANDOM_VEHICLE_WANDER_ENABLED

```c
// 0x92D2F165D48A28BA
void _SET_RANDOM_VEHICLE_WANDER_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91020",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_RANDOM_VEHICLE_WANDER_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> when enabling, adds vehicle component 0x30023 (14052a0c0) if missing, then 14589cde0(comp,bool); callers switchscenes / story000 beside TASK_VEHICLE_DRIVE_WANDER and SET_DRIVE_TASK_DRIVING_STYLE; name placed after SET_RANDOM_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME, the component was not read"
}
```
