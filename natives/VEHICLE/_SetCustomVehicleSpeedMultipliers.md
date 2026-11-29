---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_CUSTOM_VEHICLE_SPEED_MULTIPLIERS

```c
// 0x1B9C1D158B720C17
void _SET_CUSTOM_VEHICLE_SPEED_MULTIPLIERS(Entity p0, float p1, float p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A8ED60",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_CUSTOM_VEHICLE_SPEED_MULTIPLIERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float, float, float) -> driver AI (141155000) +0xcd0, +0xcd8, +0xcd4 and +0x3078 |= 2; scripts reset (1,1,1) beside SET_DRIVER_ABILITY/RACING_MODIFIER/AGGRESSIVENESS(1.0), or pass 0.66 x3, (1,1,1.25) beside waypoint playback speed overrides; must sort above SET_CURRENT_PED_WEAPON; the model's estimate"
}
```
