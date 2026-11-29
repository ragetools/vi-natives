---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_GET_POI_ENTRANCES

```c
// 0xB4050785364D865A
Entity _TRY_GET_POI_ENTRANCES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92BA0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "MAP::_TRY_GET_POI_ENTRANCES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, &found) -> array: FUN_143e94a10 counts (FUN_142b16400, map 0x1498f8120) and fetches (FUN_142b15ab0) the entry, returning its +8 data as a managed array (count, type 0x20) and found = 1; same manager as 0x3F78; contents unknown"
}
```
