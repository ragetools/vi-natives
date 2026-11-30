---
ns: GRAPHICS
aliases: ["_ADD_BLOOD_POOL_2"]
confidence: rage.tools exe-ghidra-medium
---
## _ADD_BLOOD_POOL_AT_COORDS_WITH_PARAMS

```c
// 0x8A54239508F7D679
void _ADD_BLOOD_POOL_AT_COORDS_WITH_PARAMS(Vector3 p0, float p1, float p2, float p3, BOOL p4, float p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x03C042F0",
 "calls": 11,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "Builds a blood pool decal at coords with size/growth/alpha params (143c394e0 -> shared blood pool adder 1457c46d0 used by the ped variants); scripts pass bone coords, 0.8, 1.2, 0.5. Renamed from _2: AtCoordsWithParams sorts before AtCoords like the ForPed pair"
}
```
