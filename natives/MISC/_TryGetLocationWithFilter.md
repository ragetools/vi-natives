---
ns: MISC
aliases: ["_TRY_GET_POI_WITH_FILTER"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_WITH_FILTER

```c
// 0x8B0CFD21E25B51C4
BOOL _TRY_GET_LOCATION_WITH_FILTER(Any p0, Any p1, Any p2, int p3, int p4, Entity p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03E92D90",
 "calls": 3,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_WITH_FILTER",
 "estimate_confidence": "low",
 "estimate_evidence": "142B3E1E0 queries script arrays (count +8, data +0x28) of locations/tags and fills out +0x18..+0x24 from the match (id and record +0x30/+0x34/+0x38); scripts return out.f_18 as the found location id."
}
```
