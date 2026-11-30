---
ns: VEHICLE
aliases: ["_SET_TYRE_LOCK_STATE"]
confidence: rage.tools estimate low
---
## _SET_TYRE_TRACTION_MODE

```c
// 0x26C8AB6462ED073B
void _SET_TYRE_TRACTION_MODE(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91850",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_TYRE_TRACTION_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, int -1..3): wheels component 14515d910 +0x154 = per-archetype table value for three specific model hashes (0 for -1), then refreshes every wheel; scripts pass 3 beside SET_CAN_ADJUST_GROUND_CLEARANCE on off-road vehicles"
}
```
