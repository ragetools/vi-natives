---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_GET_POI_INFO

```c
// 0xE303B820846F6E53
BOOL _TRY_GET_POI_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92C70",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MAP::_TRY_GET_POI_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, &out) -> bool: checks the calling thread (144f61f00/144f61f30), then the map DAT_1498f8200/8208 (0x30-byte entries keyed by the id)"
}
```
