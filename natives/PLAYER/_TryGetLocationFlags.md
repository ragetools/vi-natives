---
ns: PLAYER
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
 "estimate": "PLAYER::_TRY_GET_LOCATION_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, u8* out) -> bool via FUN_14450ddf0: map 0 of DAT_149e24e78, an entry byte; scripts test (out & 4) and fall back to 0x0272 (the map-1 twin); the map-0 trio CATEGORY < DISPLAY_INFO < FLAGS mirrors the map-1 trio CD925 < BA43 < 0272 in handler order"
}
```
