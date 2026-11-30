---
ns: VEHICLE
aliases: ["_PROTECT_VEHICLE_FLAG"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_IS_PROTECTED

```c
// 0x3D56226E656A4724
void _SET_VEHICLE_IS_PROTECTED(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C770",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_IS_PROTECTED",
 "estimate_confidence": "low",
 "estimate_evidence": "Checks archetype type (train/boat class tests), then component 1406ca280 +0x298 bit 3 = bool; set to 1 with SET_VEHICLE_STRONG and SET_VEHICLE_IS_CONSIDERED_BY_PLAYER(0), and on train carriages; meaning guessed."
}
```
