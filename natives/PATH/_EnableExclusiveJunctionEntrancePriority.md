---
ns: PATH
aliases: ["_ENSURE_ROUTE_TO_COORD"]
confidence: rage.tools estimate low
---
## _ENABLE_EXCLUSIVE_JUNCTION_ENTRANCE_PRIORITY

```c
// 0xC8F712EF944356CC
BOOL _ENABLE_EXCLUSIVE_JUNCTION_ENTRANCE_PRIORITY(int p0, Vector3 p1, int p2);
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
 "estimate": "PATH::_ENABLE_EXCLUSIVE_JUNCTION_ENTRANCE_PRIORITY",
 "estimate_confidence": "low",
 "estimate_evidence": "junction record (same resolver as _JUNCTION_GET_ENTRANCE_INFO family), picks entrance nearest coords (1435f1cb0, <30m), writes +0xc30=0x101, +0xc34 entrance node, +0xc38 duration, +0xc3c now; twin of 2570 (mode 1); chase scripts pass 20000 ms"
}
```
