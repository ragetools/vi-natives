---
ns: VEHICLE
aliases: ["STOP_PLAYBACK_RECORDED_VEHICLE"]
confidence: rage.tools estimate low
---
## _STOP_FOLLOW_VEHICLE_OFFSET

```c
// 0x528B413D75A2E3E8
void _STOP_FOLLOW_VEHICLE_OFFSET(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A95920",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_STOP_FOLLOW_VEHICLE_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "Same engine-task lookup as 0xBD34 (task 0x224..0x226 by vehicle type) and writes 0x1ffff (no target) into its +600; airportheistfinale calls it before re-issuing 0xBD34 and before _CLEAR_VEHICLE_TASKS.",
 "scripthook_vi_guess": "STOP_PLAYBACK_RECORDED_VEHICLE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
