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
 "estimate_evidence": "Same argument store as 0x9887; 1429304d0 converts the text through 143dfd980 into a 16-byte value the script turns into a 20-byte struct; returns found. Second of the four typed getters (BOOL < GUID < HASH < INT)."
}
```
