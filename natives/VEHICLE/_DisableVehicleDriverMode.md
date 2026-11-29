---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_DRIVER_MODE

```c
// 0xDCDA5E7A5BF07361
void _DISABLE_VEHICLE_DRIVER_MODE(Entity p0, int p1);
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
 "estimate": "VEHICLE::_DISABLE_VEHICLE_DRIVER_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int); 1444f70e0: driver AI component 0x30011 +0x130, 144a674e0(x, int); one call sets 0 on every vehicle of a list; sorts before DOES_BLIP_EXIST"
}
```
