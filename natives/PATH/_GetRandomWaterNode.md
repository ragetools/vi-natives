---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _GET_RANDOM_WATER_NODE

```c
// 0xA0F855F83DB2884B
BOOL _GET_RANDOM_WATER_NODE(Vector3 p0, float p1, BOOL p2, BOOL p3, BOOL p4, Any* p5, Any* p6);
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
 "rva": "0x0445EA60",
 "calls": 6,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "(vec, radius, bool, int, int, &pos, &node id) -> bool: 1420f3660 calls the random-node search 141b6f800 with its node-kind flag R9B=1, where GET_RANDOM_VEHICLE_NODE (141b6f7a0) passes 0; same 8 cells as that neighbour; scripts use radius 100.0 around offsets; water vs other node kind not proven"
}
```
