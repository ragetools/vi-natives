---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _REGISTER_VEHICLE_IN_LOCK_VOLUME

```c
// 0x399E0CA5841E1407
void _REGISTER_VEHICLE_IN_LOCK_VOLUME(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8CAF0",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_REGISTER_VEHICLE_IN_LOCK_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh,bool): vehicle comp 0x26 (1408a1820) +0x10 bit 16 = bool; used beside REQUEST_VOLUME_LOCK_WITH_ARGS/_RELEASE_LOCK_VOLUME and SET_TRANSPORT_CONFIG_FLAG; bracket (REFILL_,RELEASE_LOCK_VOLUME) if those guesses hold"
}
```
