---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_IS_PLAYER_ALLY

```c
// 0xF8AF6C4B3908C2AD
void _SET_VEHICLE_IS_PLAYER_ALLY(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (CVehicle via FUN_140d35050, bool): FUN_145dad160 sets bit 10 of +0x10 in vehicle component FUN_1408a1820; scripts clear it in the same release loop that clears ped twin 0x6FFA; sorts before SET_VEHICLE_POPULATION_BUDGET"
}
```
