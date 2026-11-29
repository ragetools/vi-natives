---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_HEADLIGHTS_DISABLED

```c
// 0x815106AA134B48C1
void _SET_VEHICLE_HEADLIGHTS_DISABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A937E0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_HEADLIGHTS_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 0x1c +0x61 bit3; callers set it with SET_VEHICLE_HAS_UNBREAKABLE_LIGHTS, SET_VEHICLE_STRONG and tyres-can-burst; bracket SET_VEHICLE_HEADLIGHT_SHADOWS..SET_VEHICLE_INACTIVE_DURING_PLAYBACK (SET_VEHICLE_IN_CAR_MOD_SHOP fits the cells but not the component); guessed"
}
```
