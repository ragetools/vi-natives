---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_TYRE_BREAKABLE

```c
// 0x066BB7701A1F08A3
void _SET_VEHICLE_TYRE_BREAKABLE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A94C10",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_TYRE_BREAKABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, wheel index, bool) -> FUN_144a9bef0: wheels component FUN_14515d910, wheel by DAT_1466cea50[index], byte +0xbdc = bool; scripts pass wheels 4/5 with SET_VEHICLE_HAS_STRONG_AXLES; sorts SET_VEHICLE_TURRET_SPEED_THIS_FRAME..SET_VEHICLE_TYRE_BURST; flag meaning guessed"
}
```
