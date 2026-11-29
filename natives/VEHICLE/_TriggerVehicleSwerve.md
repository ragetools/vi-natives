---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _TRIGGER_VEHICLE_SWERVE

```c
// 0xDC8C88C37BC1E494
void _TRIGGER_VEHICLE_SWERVE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96470",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_TRIGGER_VEHICLE_SWERVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> FUN_144a99610: fills a parameter block (-1,1,1,1 floats, -1, flags 1,1, bool) and calls FUN_1459ac480(vehicle), which reads the wheels, damage and 0x144ec2d10 components; scripts pass a random bool (a side); sorts before the 0x14DE..TRY_ run (the TRANSITION_SCENARIO_TO_CONDITIONAL_ANIM anchor is context+layout only); words from the earlier estimate"
}
```
