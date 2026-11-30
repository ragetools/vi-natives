---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _FIND_CLOSEST_LOCATION_OF_TYPE_WITH_FLAG

```c
// 0xD55CEF67E43D72EB
int _FIND_CLOSEST_LOCATION_OF_TYPE_WITH_FLAG(Vector3 coords, float radius, Hash type, BOOL flag);
```

## Parameters
* **coords**:
* **radius**:
* **type**:
* **flag**:

## Return value

## Research
```json
{
 "rva": "0x03CD0660",
 "calls": 16,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "FUN_143ce38f0 -> FUN_142f6a2b0 (location distance search) with the bool and fixed mode 1; calls like (player coords, inf, 0xA69609A4, 1). | blind second reading: _FIND_CLOSEST_LOCATION_IN_RADIUS_WITH_TYPE"
}
```
