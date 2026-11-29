---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DEEPLINK_ARG_HASH

```c
// 0xFF0AA891B3A969D9
BOOL _GET_DEEPLINK_ARG_HASH(int p0, Any* p1);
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
 "estimate_evidence": "confidence:low: (key, &out) -> found: same argument store, 142930470 converts through 144fc2180 to a 4-byte value; third of the four typed argument getters"
}
```
