---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_CATEGORY

```c
// 0x382E44B1F99F91B5
BOOL _TRY_GET_LOCATION_CATEGORY(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04509BF0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, u8* out) -> bool via FUN_14450e260: static swiss map DAT_149e24e78 (groups 0x390, 16 entries of 0x38), entry byte +0x18; scripts call it, fall back to 0xCD925ECB (the same lookup in the second map at +0x10) and switch on the same values (12, 15, 17, 18/19, 7, 30), so the two maps share one enum; the ids are location hashes, also passed to _GET_CONTENT_LOCATION_STATE"
}
```
