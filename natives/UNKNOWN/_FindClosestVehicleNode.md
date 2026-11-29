---
ns: UNKNOWN
confidence: rage.tools exe-behaviour-medium
---
## _FIND_CLOSEST_VEHICLE_NODE

```c
// 0x079672557DDCDDD8
int _FIND_CLOSEST_VEHICLE_NODE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445D730",
 "calls": 42,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(&search params: coords, radius 25.0, flag bitsets) -> node id: 141a2e900 copies the params (141a2e970, 0x33 flag bits) and searches path nodes (14513b940); the result goes to IS_VEHICLE_NODE_ID_VALID and GET_VEHICLE_NODE_POSITION; just before FIND_SCENARIO_OF_TYPE_HASH"
}
```
