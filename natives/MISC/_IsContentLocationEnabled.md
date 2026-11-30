---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_CONTENT_LOCATION_ENABLED

```c
// 0xABB2FEE2751F2952
BOOL _IS_CONTENT_LOCATION_ENABLED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3F80",
 "calls": 104,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_CONTENT_LOCATION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Content-location table DAT_149e25070 (0xd10 entries) lookup by hash, reads an entry flag byte; scripts do if this(h)==0 then 0x4800(h,1), a check-then-set pair on locations such as gym/motel/club"
}
```
