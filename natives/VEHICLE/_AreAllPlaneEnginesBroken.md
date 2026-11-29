---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ARE_ALL_PLANE_ENGINES_BROKEN

```c
// 0xDB6F2B9CDDEE9300
BOOL _ARE_ALL_PLANE_ENGINES_BROKEN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A97C70",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_ARE_ALL_PLANE_ENGINES_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: 144a97da0: vehicle type byte +0xFA == 1, component 144ebbf10, true when count +0x2c4 is 0 or no 0x540-byte entry passes 145056820; crop-dusting and smuggler plane missions test it beside IS_VEHICLE_DRIVEABLE and body health; entries as engines guessed"
}
```
