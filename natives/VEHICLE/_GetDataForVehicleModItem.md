---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_DATA_FOR_VEHICLE_MOD_ITEM

```c
// 0xD41444646B7800A2
BOOL _GET_DATA_FOR_VEHICLE_MOD_ITEM(Entity p0, int p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BF3E50",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_DATA_FOR_VEHICLE_MOD_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, item hash, &bool, &int[]) -> bool: vehicle -> FUN_144ed5c20, searches the mod item table DAT_14ab83eb8 (entries in DAT_14ab83ec0, key +0x20) for the hash and fills the outputs; shared.cs walks the returned array as bit indexes against a mask; bracket GET_CURRENT_TRACK_* < x < _GET_DRIVER_SEAT_INDEX"
}
```
