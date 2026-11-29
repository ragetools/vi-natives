---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_WHEEL_RADIUS

```c
// 0xF6391E3C4090072A
BOOL _GET_VEHICLE_WHEEL_RADIUS(Any* p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03182890",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(vehicleRef, boneHash, &out) -> bool: wheel by bone hash, out = 0x14518e0c0(wheel) = +0x1290 minus burst deflection (1-health)*(+0x1290-(+0x12c8+0x1294)), or rim value +0x1294 when flag 0x40 is set. Script calls it with wheel_lf/wheel_lr when ref type is 2 (vehicle); default fallback 0.35"
}
```
