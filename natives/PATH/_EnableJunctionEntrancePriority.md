---
ns: PATH
aliases: ["_EVALUATE_ROUTE_TO_COORD"]
confidence: rage.tools estimate low
---
## _ENABLE_JUNCTION_ENTRANCE_PRIORITY

```c
// 0x257073C642C90323
BOOL _ENABLE_JUNCTION_ENTRANCE_PRIORITY(int p0, Vector3 p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0445D500",
 "calls": 16,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PATH::_ENABLE_JUNCTION_ENTRANCE_PRIORITY",
 "estimate_confidence": "low",
 "estimate_evidence": "twin of C8F7 (1444870b0): junction record, entrance nearest coords -> +0xc34, mode +0xc30=1, duration +0xc38, start time +0xc3c; scripts call it with -1/10000 ms after _GET_JUNCTION_ID_CLOSEST_TO_COORDS (59B3)"
}
```
