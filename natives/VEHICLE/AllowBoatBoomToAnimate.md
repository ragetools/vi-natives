---
ns: VEHICLE
confidence: rage.tools estimate low
---
## ALLOW_BOAT_BOOM_TO_ANIMATE

```c
// 0x07E9C92EEC14D8A4
void ALLOW_BOAT_BOOM_TO_ANIMATE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E830",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::ALLOW_BOAT_BOOM_TO_ANIMATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: GTA V (vehicle, bool) = 3 cells, not taken: FUN_144abda50 sets bit 0 of +0x60 of vehicle component FUN_144fe39f0 to the bool; calls toggle it on airboats and boats (introairboat, robbergetawaydriver) and set 0 beside SET_VEHICLE_TYRES_CAN_BURST; fits the bracket after ADD_VEHICLE_UPSIDEDOWN_CHECK, but nothing ties the bit to a boom"
}
```
