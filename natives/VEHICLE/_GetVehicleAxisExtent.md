---
ns: VEHICLE
aliases: ["GET_VEHICLE_ACCELERATION"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_AXIS_EXTENT

```c
// 0xD4D958DC886674C1
float _GET_VEHICLE_AXIS_EXTENT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A860E0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_AXIS_EXTENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, index < 3 -> component 14518cf60 child of type 3, FUN_140682120(child+0x20, index) entry (0x48 stride) +0x34 float, else FLT_MAX; scripts scale it (x11 clamped 4..11) for a camera offset",
 "scripthook_vi_guess": "GET_VEHICLE_ACCELERATION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
