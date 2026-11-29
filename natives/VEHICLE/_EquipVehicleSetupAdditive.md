---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _EQUIP_VEHICLE_SETUP_ADDITIVE

```c
// 0x0BD67FB8D7739376
BOOL _EQUIP_VEHICLE_SETUP_ADDITIVE(Entity p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A814A0",
 "calls": 7,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "VEHICLE::_EQUIP_VEHICLE_SETUP_ADDITIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int, int setup, bool) -> bool: 1424ef550(veh, arg2, 0, arg4), then 1432e87b0(setup) releases the setup built by 0x07F708582FFBA237 (_BAKE_VEHICLE_SETUP_HASH in wave 3); scripts call it after 0x6641 (_APPLY_VEHICLE_DATA_PRESET) and before SET_VEHICLE_DOORS_LOCKED; 0x0C99 is the same call with mode 1, so the words for the two modes are guesses"
}
```
