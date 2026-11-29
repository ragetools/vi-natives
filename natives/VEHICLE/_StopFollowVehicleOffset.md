---
ns: VEHICLE
aliases: ["STOP_PLAYBACK_RECORDED_VEHICLE"]
confidence: rage.tools estimate low
---
## _STOP_FOLLOW_VEHICLE_OFFSET

```c
// 0x528B413D75A2E3E8
void _STOP_FOLLOW_VEHICLE_OFFSET(Entity p0);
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
 "estimate_evidence": "confidence:low: (vehicle) -> 144a9a850: same task lookup 144a11ba0 (engine task 0x224..0x226 by vehicle type) then 144a11b90 ends it; airportheistfinale calls it before re-issuing 0xBD34 with new values and at cleanup with CLEAR_PED_TASKS/_CLEAR_VEHICLE_TASKS; pairs with 0xBD34",
 "scripthook_vi_guess": "STOP_PLAYBACK_RECORDED_VEHICLE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
