---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_FORCE_LOCKED

```c
// 0xE58DF7C6A242574A
void _SET_VEHICLE_FORCE_LOCKED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A93360",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_FORCE_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9d720: vehicle component 0x2e (14502b780) +0x254 bit 5 = bool; scripts set 1 beside SET_VEHICLE_DOORS_LOCKED, STOP_SCRIPTED_CONVERSATION and _WARP_PED_OUT_OF_VEHICLE; bracket SET_VEHICLE_FIXED..SET_VEHICLE_FORWARD_SPEED; words from the earlier estimate only"
}
```
