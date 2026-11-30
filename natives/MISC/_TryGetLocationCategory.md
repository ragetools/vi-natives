---
ns: MISC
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
 "estimate": "MISC::_TRY_GET_LOCATION_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450e260: static swiss map 0x149e24e78 (groups 0x390, 16 entries of 0x38) keyed by location hash, writes entry byte +0x18; scripts fall back to 0xCD925ECB (_TRY_GET_LOCATION_TYPE) when it fails."
}
```
