---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CRIME_RESPONSE_DISABLED

```c
// 0x7B82813A5F4CB43F
void _SET_VEHICLE_CRIME_RESPONSE_DISABLED(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9e5c0: vehicle component 0x2e (14502b780) +0x254 bit 7 = bool (bits 5 and 16 are 0xE58D and 0x653C); introprison sets 1 on a scripted vehicle, cleared when the player enters it, near GET_PLAYER_WANTED_LEVEL checks; words guessed"
}
```
