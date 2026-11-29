---
ns: PED
confidence: rage.tools estimate low
---
## _GET_TRAFFIC_REACTION_FLAG

```c
// 0xBC06F313686F26B2
BOOL _GET_TRAFFIC_REACTION_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A85E20",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_TRAFFIC_REACTION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CPed, bit index -> bit test of component 14520f7a0 +0x5c; its setter 0xE56DFA02B0C7B1A4 (ped, bit, bool) lies between SET_RANDOM_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME and SET_TRAIN_CRUISE_SPEED, so both fit TRAF < TRAIN; REACTION is the earlier estimate"
}
```
