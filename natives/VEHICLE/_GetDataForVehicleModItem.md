---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_DATA_FOR_VEHICLE_MOD_ITEM

```c
// 0xD41444646B7800A2
BOOL _GET_DATA_FOR_VEHICLE_MOD_ITEM(Vehicle p0, int p1, Any* p2, Any* p3);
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
 "estimate_evidence": "Resolves the vehicle's mod data, binary-searches an item table by hash (+0x20 key, +0x19 enabled) and fills the two out references; returns false when not found; shared.cs then iterates the array."
}
```
