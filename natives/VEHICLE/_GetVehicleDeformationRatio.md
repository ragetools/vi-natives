---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_DEFORMATION_RATIO

```c
// 0xC2A9EC39C422A806
float _GET_VEHICLE_DEFORMATION_RATIO(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02B78CE0",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_DEFORMATION_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> float at damage component (FUN_144db7b80)+0x6c; scripts compare 0.15..0.7 and sum it with 0xB682 (+0x68) and 0xC26C (+0x70) into one overall damage; which kind of damage +0x6c holds is a guess"
}
```
