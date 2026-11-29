---
ns: VEHICLE
aliases: ["SKIP_TIME_IN_PLAYBACK_RECORDED_VEHICLE"]
confidence: rage.tools estimate low
---
## _SHAKE_VEHICLE

```c
// 0xAB0EAE71BC5183FC
void _SHAKE_VEHICLE(Entity p0, float p1);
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
 "estimate": "VEHICLE::_SHAKE_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float 0..1) -> 144a9af90: veh+0x28 -> 144f56f90, value checked in 0..1, 141208100(obj, value, 0); backseatholdup calls 0.7 then 0 beside SET_PED_CONFIG_FLAG and GET_ENTITY_SPEED; what 141208100 drives is not read",
 "scripthook_vi_guess": "SKIP_TIME_IN_PLAYBACK_RECORDED_VEHICLE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
