---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _IS_ROAD_NODE_REGION_LOADED

```c
// 0x37E7EAF72A7ECC79
BOOL _IS_ROAD_NODE_REGION_LOADED(float p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445FF80",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(x, y) -> bool: 14522b360 turns x,y into the path region index (144e91d50 + 0x3c * 144e91d80) of [0x14a9e88c0] and returns !14545bee0(region); scripts poll it up to 10 s before using nodes there"
}
```
