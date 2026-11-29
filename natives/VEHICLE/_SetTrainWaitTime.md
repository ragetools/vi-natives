---
ns: VEHICLE
aliases: ["SET_TRANSFORM_RATE_FOR_ANIMATION"]
confidence: rage.tools estimate low
---
## _SET_TRAIN_WAIT_TIME

```c
// 0x99464807E038E5FF
void _SET_TRAIN_WAIT_TIME(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A917F0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_TRAIN_WAIT_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> 144a9f940: types 13..14 only, task component 144fe39f0 list +0x78, engine task 0x205 (1408a3b20), float +0x264 = value or the default 145fc6f50 when negative; called with 0 on mission trains beside _SET_TRAIN_STOPS_FOR_STATIONS; after that name and before 0x26C8",
 "scripthook_vi_guess": "SET_TRANSFORM_RATE_FOR_ANIMATION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
