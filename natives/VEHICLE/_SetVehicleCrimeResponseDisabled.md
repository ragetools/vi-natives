---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CRIME_RESPONSE_DISABLED

```c
// 0x7B82813A5F4CB43F
void _SET_VEHICLE_CRIME_RESPONSE_DISABLED(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92690",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CRIME_RESPONSE_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component 0x2e (shared with SET_VEHICLE_WILL_TELL_OTHERS_TO_HURRY) +0x254 bit 7 = bool; set 1 on a scripted vehicle in introprison/cartelkidnap, cleared once the player uses it; noun guessed"
}
```
