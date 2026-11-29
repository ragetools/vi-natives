---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_SCOPE_HASHES_WITH_FILTER

```c
// 0x99933F39324E25B7
Any _TAG_GET_SCOPE_HASHES_WITH_FILTER(int p0, Any p1, Any p2, Any p3, Any p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04467850",
 "calls": 61,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_SCOPE_HASHES_WITH_FILTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scope, 4-cell filter holding a hash array) -> 141c8cf00 -> 141c8d2d0 + 1417b90d0: managed array of tag hashes; scripts loop it into _TAG_GET_VOLUME_DATA(tag, scope, &v) then _CREATE_VOLUME_BY_HASH; between SCENARIO_POINT and SCOPE_INDEX"
}
```
