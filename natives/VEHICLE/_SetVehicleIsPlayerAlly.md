---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_IS_PLAYER_ALLY

```c
// 0xF8AF6C4B3908C2AD
void _SET_VEHICLE_IS_PLAYER_ALLY(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8B40",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_IS_PLAYER_ALLY",
 "estimate_confidence": "low",
 "estimate_evidence": "(Vehicle, bool): 0x145dad160 sets bit 10 of +0x10 in the vehicle's component (0x1408a1820 on +0x9c); scripts set 1 for a vehicle that is not the player's current one and clear it in a release loop. Noun is a guess."
}
```
