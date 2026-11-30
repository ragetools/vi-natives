---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DEEPLINK_ARG_HASH

```c
// 0xFF0AA891B3A969D9
BOOL _GET_DEEPLINK_ARG_HASH(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1400",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DEEPLINK_ARG_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Same argument store as 0x9887; 142930470 converts the text through 144fc2180 to a 4-byte hash written to *out; returns found. Third of the four typed argument getters tried in one shared.cs chain."
}
```
