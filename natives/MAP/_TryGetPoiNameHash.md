---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_GET_POI_NAME_HASH

```c
// 0x3D6802361C5BBB26
BOOL _TRY_GET_POI_NAME_HASH(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92CD0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MAP::_TRY_GET_POI_NAME_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, &hash) -> bool: 142b19ab0 finds the record and writes the dword at record+4"
}
```
