---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_CLOSEST_POINT_IN_SCRIPT_AREA

```c
// 0x454974AD8F840A43
Vector3 _GET_CLOSEST_POINT_IN_SCRIPT_AREA(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C19570",
 "calls": 710,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "area id + Vector3 -> area shape (+0x18) vfunc +0x68(point, out); zero vector on failure; every call site measures (result - coords)^2 against a radius squared to test the distance from the player or a ped to the area"
}
```
