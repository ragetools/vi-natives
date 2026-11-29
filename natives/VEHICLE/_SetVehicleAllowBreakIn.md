---
ns: VEHICLE
aliases: ["SET_VEHICLE_ALLOW_HOMING_MISSLE_LOCKON_SYNCED"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ALLOW_BREAK_IN

```c
// 0x330984446DA4D737
void _SET_VEHICLE_ALLOW_BREAK_IN(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91C00",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_ALLOW_BREAK_IN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 0x1c (144e9dbe0), two 14006be10 calls with descriptors 146700b84 / 1466cea30 and the bool; callers carthieffail, billionairefun beside SET_VEHICLE_DOORS_LOCKED and lights; sorts in (SET_VEHICLE_ALARM..SET_VEHICLE_ALLOW_HOMING_MISSLE_LOCKON); meaning guessed",
 "scripthook_vi_guess": "SET_VEHICLE_ALLOW_HOMING_MISSLE_LOCKON_SYNCED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
