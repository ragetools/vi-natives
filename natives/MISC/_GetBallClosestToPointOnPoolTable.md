---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_BALL_CLOSEST_TO_POINT_ON_POOL_TABLE

```c
// 0x6C2973E1EC132C3D
int _GET_BALL_CLOSEST_TO_POINT_ON_POOL_TABLE(int p0, float p1, float p2, float p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03E84CD0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_GET_BALL_CLOSEST_TO_POINT_ON_POOL_TABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: manager 0x149dc5d20 is the pool-table manager (table id +0xbd0c8, transform +0xbd020; script 0x7CCF4161 compares a ball with black 0x2A13D29A); (table, x, y, 0.025, &dist) -> index or -1"
}
```
