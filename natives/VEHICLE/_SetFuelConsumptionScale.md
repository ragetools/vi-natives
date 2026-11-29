---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_FUEL_CONSUMPTION_SCALE

```c
// 0x20040CD6E8318D64
void _SET_FUEL_CONSUMPTION_SCALE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C300",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_FUEL_CONSUMPTION_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> core component 0x12 (1450572a0, the fuel-tank component) float +0xa8; set to 1.0 beside 0xF860(veh,1.0) in freewaychallenge; field meaning guessed; must sort below _SET_OVERRIDE_VEHICLE_MAX_SPEED"
}
```
