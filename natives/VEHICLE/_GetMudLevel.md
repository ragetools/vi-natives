---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_MUD_LEVEL

```c
// 0x0A701377E82B5CF3
float _GET_MUD_LEVEL(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A849E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_MUD_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> dirt component slot 0x16 (144ec8c40) float +0xBC, 0 when none; same component as GET_VEHICLE_DIRT_LEVEL (+0xA4) and _GET_INTERIOR_DIRT_LEVEL (+0xAC); the layer word is a guess"
}
```
