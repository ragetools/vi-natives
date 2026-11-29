---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _TRIGGER_PED_VEHICLE_LOCK_ACTION

```c
// 0x45CA593B91381B6F
void _TRIGGER_PED_VEHICLE_LOCK_ACTION(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A96400",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_TRIGGER_PED_VEHICLE_LOCK_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, ped, bool) -> 144a99690 -> 1424baf70(ped, vehicle, bool): builds event type 0x15 for the ped about the vehicle with hash 0x9482432E (bool true) or 0xC733EAAE (false); clubdeal always calls SET_VEHICLE_DOORS_LOCKED(veh, bool ? 1 : 2) right after, so it plays the lock/unlock action; sorts before 0xDC8C and TRIGGER_TRAIN_WHISTLE"
}
```
