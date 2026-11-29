---
ns: MISC
confidence: rage.tools estimate low
---
## _QUERY_SCRIPT_AREAS_OF_TYPE_NEAR_COORDS

```c
// 0x099EECD180E7F9E9
BOOL _QUERY_SCRIPT_AREAS_OF_TYPE_NEAR_COORDS(Vector3 p0, float p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C1A100",
 "calls": 8,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_QUERY_SCRIPT_AREAS_OF_TYPE_NEAR_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords, radius, type < 10, &array) -> bool: 142082c90 runs a spatial query (145024b40, kind 0x6d) whose callback 143c1e050 keeps areas whose extension 0x91 field +0x20 equals the type, writes their ids to a script array; scripts pass (player coords, 300.0, 6) and (pos, 10.0, 6); sorts between 0x51F5 and REMOVE_MAP_STATE_REQUEST, which excludes GET_"
}
```
