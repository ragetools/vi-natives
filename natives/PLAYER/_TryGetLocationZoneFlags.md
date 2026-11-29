---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ZONE_FLAGS

```c
// 0x0272DACEE5EA99AD
BOOL _TRY_GET_LOCATION_ZONE_FLAGS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0450A2B0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_ZONE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, u8* out) -> bool via FUN_14450d4e0: second map of DAT_149e24e78, an entry byte; fallback of 0x4DE9 in gamemodes (flags & 4)"
}
```
