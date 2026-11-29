---
ns: VEHICLE
aliases: ["SET_VEHICLE_ACT_AS_IF_HAS_SIREN_ON"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_AI_CAN_USE_SIREN

```c
// 0x313396396BBC68B5
void _SET_VEHICLE_AI_CAN_USE_SIREN(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91A20",
 "calls": 51,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_AI_CAN_USE_SIREN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> vehicle flag component 0x30011 +0x10 bit0, notify index 0 (142e52170); set 1 with a waypoint task, 0 after _CLEAR_VEHICLE_TASKS, near SET_SIREN_WITH_NO_DRIVER; inside (SET_VEHICLE_AI_CAN_USE_EXCLUSIVE_SEATS..SET_VEHICLE_ALARM); flag meaning guessed",
 "scripthook_vi_guess": "SET_VEHICLE_ACT_AS_IF_HAS_SIREN_ON",
 "scripthook_vi_confidence": "inferred-medium"
}
```
