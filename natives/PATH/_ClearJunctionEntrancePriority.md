---
ns: PATH
aliases: ["_CLEAR_ROUTE_REQUEST"]
confidence: rage.tools estimate low
---
## _CLEAR_JUNCTION_ENTRANCE_PRIORITY

```c
// 0xC49EC99CF953A24B
void _CLEAR_JUNCTION_ENTRANCE_PRIORITY(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0445CE90",
 "calls": 27,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PATH::_CLEAR_JUNCTION_ENTRANCE_PRIORITY",
 "estimate_confidence": "low",
 "estimate_evidence": "finds the record via 141545c40 (map 14a1e78c0) and zeroes +0xc30/+0xc34/+0xc38; the id comes from 0x59B3347D(coords, &id) at fixed coordinates"
}
```
