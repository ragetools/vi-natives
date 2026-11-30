---
ns: VEHICLE
aliases: ["SET_TRANSFORM_RATE_FOR_ANIMATION"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_TRAIN_WAIT_TIME

```c
// 0x99464807E038E5FF
void _SET_TRAIN_WAIT_TIME(Vehicle train, float time);
```

## Parameters
* **train**:
* **time**:

## Research
```json
{
 "rva": "0x04A917F0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float): types 13..14 (trains) only, task component list, engine task 0x205, float +0x264 = value or default when negative; callers pass 0 in train cleanup next to SET_TRAIN_CRUISE_SPEED(0) and _SET_TRAIN_STOPS_FOR_STATIONS(0) | blind second reading: _SET_TRAIN_WAIT_TIME_AT_STATIONS",
 "scripthook_vi_guess": "SET_TRANSFORM_RATE_FOR_ANIMATION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
