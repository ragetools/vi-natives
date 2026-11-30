---
ns: MISC
aliases: ["_TRY_IS_POI_OPEN_AT_TIME"]
confidence: rage.tools estimate low
---
## _TRY_GET_MATCHING_LOCATION

```c
// 0x8FA3EB75D0CF4B5B
BOOL _TRY_GET_MATCHING_LOCATION(Any p0, Any p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E92E10",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_MATCHING_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "141B81660: in the script context resolves a cached object then matches script arrays via 141B81820, writes the id and two sub-records (1414BFE90, 141B81AA0); one call site reads 4 cells out. Name follows the family order only."
}
```
