---
ns: ANIMSCRIPT
aliases: ["_GET_VEHICLE_WHEEL_RADIUS"]
confidence: rage.tools exe-ghidra-medium
---
## _ANIMSCRIPT_GET_VEHICLE_WHEEL_RADIUS

```c
// 0xF6391E3C4090072A
BOOL _ANIMSCRIPT_GET_VEHICLE_WHEEL_RADIUS(Any* p0, Hash p1, Vector3* p2);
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
 "evidence": "wheel by bone hash, out = 14518e0c0(wheel) = +0x1290 minus burst deflection, or rim +0x1294; script passes wheel_lf/wheel_lr, fallback 0.35; ANIMSCRIPT_ prefix sorts it before _ANIMSCRIPT_IS_PED_IN_ANY_VEHICLE"
}
```
