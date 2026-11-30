---
ns: VEHICLE
aliases: ["SKIP_TIME_IN_PLAYBACK_RECORDED_VEHICLE", "_SHAKE_VEHICLE"]
confidence: rage.tools estimate low
---
## _SHOW_VEHICLE_DOME_LIGHT_INTENSITY

```c
// 0xAB0EAE71BC5183FC
void _SHOW_VEHICLE_DOME_LIGHT_INTENSITY(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A95500",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SHOW_VEHICLE_DOME_LIGHT_INTENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Object at vehicle+0x28: stores float in 0..1 at +0x678, max with +0x67c into +0x64 and marks dirty; backseatholdup passes 0.7 then 0 beside SET_VEHICLE_INTERIORLIGHT. Effect not confirmed.",
 "scripthook_vi_guess": "SKIP_TIME_IN_PLAYBACK_RECORDED_VEHICLE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
