---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_BEACHED_BOAT_SPEED_SCALE

```c
// 0xBDCF7852670F10D8
void _SET_BEACHED_BOAT_SPEED_SCALE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E4A0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_BEACHED_BOAT_SPEED_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> boat component 144f80af0 (the anchor component of _SET_ANCHOR_DRIFT_DISTANCE) +0x6a8 = value clamped to [0.1, 1]; lifeguardtower sets 0.1 while _IS_BOAT_GROUNDED and 1.0 otherwise; must sort between 0xBA00 and SET_BIKE_ON_STAND, so not SET_BOAT_; quantity guessed"
}
```
