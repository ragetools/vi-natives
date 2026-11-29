---
ns: UNKNOWN
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_NODE_TYPE

```c
// 0xFBB64A2F78B3A94C
BOOL _GET_VEHICLE_NODE_TYPE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445F680",
 "calls": 26,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(node id, &int) -> bool: 141490fa0 resolves the node and writes byte +0x2b; scripts accept values <=1 or ==11 after _FIND_CLOSEST_VEHICLE_NODE; after GET_VEHICLE_NODE_PROPERTIES; the field's meaning is a guess"
}
```
