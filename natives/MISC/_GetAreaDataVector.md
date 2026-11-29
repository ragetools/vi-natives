---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_AREA_DATA_VECTOR

```c
// 0x74D8C81302912328
BOOL _GET_AREA_DATA_VECTOR(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C193F0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(area id, key, &Vector3) -> 143c1f030: same keyed area data, value type 4, copies 16 bytes (+0x10/+0x18) to the out vector; after E519 and before _GET_BOUNDING_RADIUS_OF_SCRIPT_AREA"
}
```
