---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _ENSURE_ROUTE_TO_COORD

```c
// 0xC8F712EF944356CC
BOOL _ENSURE_ROUTE_TO_COORD(int p0, Vector3 p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0445D440",
 "calls": 56,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "UNKNOWN::_ENSURE_ROUTE_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, vec, ms) -> bool: record 141545c40, 1435f1cb0 picks the record node nearest the coord, sets +0xc30=0x101, +0xc34 node, +0xc38 timeout (30000, -1), +0xc3c frame; 2570 is the same with mode 1; name from the model guess, fits CREATE_SCENARIO_POINT_HASH..FIND_SCENARIO_OF_TYPE_HASH"
}
```
