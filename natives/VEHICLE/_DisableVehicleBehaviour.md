---
ns: VEHICLE
aliases: ["_DISABLE_VEHICLE_DRIVER_MODE"]
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_BEHAVIOUR

```c
// 0xDCDA5E7A5BF07361
void _DISABLE_VEHICLE_BEHAVIOUR(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044BDAC0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_DISABLE_VEHICLE_BEHAVIOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "vehicle driver AI component (144e24670): passes the int to its state object (1456b18c0) and when that empties clears bit 23 and calls vf+0x20; one script call sets 0 on every vehicle of a list"
}
```
