---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_MAX_SPEED_FACTOR_FOR_DRIVER

```c
// 0x5C14911DCD0BCDF9
void _SET_MAX_SPEED_FACTOR_FOR_DRIVER(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506D30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_MAX_SPEED_FACTOR_FOR_DRIVER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float) -> FUN_1445121e0: ped component FUN_144ef6280(+0x9C) +0x184 = clamp(x,0,1); robberboatchase calls it on the driver right after SET_DRIVER_RACING_MODIFIER/AGGRESSIVENESS/ABILITY (0.9); the property is unknown"
}
```
