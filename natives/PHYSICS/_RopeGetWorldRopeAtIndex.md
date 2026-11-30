---
ns: PHYSICS
aliases: ["TARGET_POINT_FROM_INDEX"]
confidence: rage.tools estimate low
---
## _ROPE_GET_WORLD_ROPE_AT_INDEX

```c
// 0xE17F9516415B48A3
Entity _ROPE_GET_WORLD_ROPE_AT_INDEX(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04461830",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PHYSICS::_ROPE_GET_WORLD_ROPE_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "Same as 0xF045 but on the global rope manager *14ab6c900: 142e7cd60(mgr,a,b) picks a live rope and returns its object handle; script checks for a null handle"
}
```
