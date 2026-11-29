---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _FIND_CLOSEST_LOCATIONS_OF_TYPE

```c
// 0xCEEF9DE3BABB7872
BOOL _FIND_CLOSEST_LOCATIONS_OF_TYPE(Vector3 p0, float p1, int p2, BOOL p3, BOOL p4, int p5, Any* p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03CD0800",
 "calls": 9,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "(Vector3, radius, type, bool, bool, int, &array) -> bool: FUN_143ce33c0 turns the two bools into the flag pair and calls the same core FUN_143ce3430 as 0x1D08; follows _FIND_CLOSEST_LOCATION_OF_TYPE in the bracket"
}
```
