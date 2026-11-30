---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_FLAGS

```c
// 0x4DE9EE52F9F0508C
BOOL _TRY_GET_LOCATION_FLAGS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04509CB0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450ddf0: swiss map 0 of DAT_149e24e78 (0x390 groups, 0x38 entries) by hash, copies flag bits of entry byte +0x19 into *out; gamemodes tests (out & 1) and falls back to 0x0272 (the map-1 twin)."
}
```
