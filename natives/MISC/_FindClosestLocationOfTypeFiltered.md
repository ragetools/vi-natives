---
ns: MISC
confidence: rage.tools estimate low
---
## _FIND_CLOSEST_LOCATION_OF_TYPE_FILTERED

```c
// 0xC805F4D4FABB1B87
int _FIND_CLOSEST_LOCATION_OF_TYPE_FILTERED(Vector3 p0, float p1, int p2, int p3, int p4);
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
 "rva": "0x03CD05D0",
 "calls": 16,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "MISC::_FIND_CLOSEST_LOCATION_OF_TYPE_FILTERED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords, radius, type hash, int, int) -> location id: FUN_143ce39b0 -> FUN_142f6a2b0 (search of location table DAT_149e25070/78 by distance), passing the two extra ints as filter values; radius literals 60/200/5000, FLT_MAX; first of three closest-location searches in handler order"
}
```
