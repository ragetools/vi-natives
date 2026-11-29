---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_BIKE_LOCKED_TO_STAND

```c
// 0x4BC5A54C77EE34E7
void _SET_BIKE_LOCKED_TO_STAND(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E500",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_BIKE_LOCKED_TO_STAND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> only vehicle type byte +0xFA 7..8, component 145504340 +0x10 bit 11 = bool; called with 0 in clubhouse/bar/carwash scripts; sorts just below SET_BIKE_ON_STAND; the model's estimate, meaning of the bit not seen"
}
```
