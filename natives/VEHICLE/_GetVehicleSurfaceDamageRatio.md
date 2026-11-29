---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_SURFACE_DAMAGE_RATIO

```c
// 0xB682036E53B403BE
float _GET_VEHICLE_SURFACE_DAMAGE_RATIO(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02B78F90",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_SURFACE_DAMAGE_RATIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> float at damage component (FUN_144db7b80)+0x68, sibling of 0xC2A9 (+0x6c) and 0xC26C (+0x70); scripts threshold it at 0.003..0.65; the noun is a guess"
}
```
