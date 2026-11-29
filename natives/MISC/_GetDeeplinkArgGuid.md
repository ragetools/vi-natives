---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DEEPLINK_ARG_GUID

```c
// 0xE56563B97106A934
BOOL _GET_DEEPLINK_ARG_GUID(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD13A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DEEPLINK_ARG_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, &out) -> found: same argument store, 1429304d0 converts through 143dfd980 into a 16-byte value the script turns into a 20-byte struct; type order BOOL < GUID < HASH < INT as in the collectable getters"
}
```
