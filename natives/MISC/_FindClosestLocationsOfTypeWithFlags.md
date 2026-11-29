---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _FIND_CLOSEST_LOCATIONS_OF_TYPE_WITH_FLAGS

```c
// 0x1D08D64CD52A2376
BOOL _FIND_CLOSEST_LOCATIONS_OF_TYPE_WITH_FLAGS(Vector3 p0, float p1, int p2, int p3, int p4, int p5, Any* p6);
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
 "rva": "0x03CD0770",
 "calls": 3,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "(Vector3, radius, type, int, int, int, &array) -> bool: FUN_143ce3430 gathers locations through FUN_141dd7020(type) within radius^2 of the point, qsorts the 12-byte (id, sub, distance) hits and copies them into a script array of struct 0xE742406DCB615B68; raw-flag core of 0xCEEF; X_SUFFIX sorts before X"
}
```
