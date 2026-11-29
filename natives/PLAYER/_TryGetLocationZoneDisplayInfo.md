---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_ZONE_DISPLAY_INFO

```c
// 0xBA435D08165B8026
BOOL _TRY_GET_LOCATION_ZONE_DISPLAY_INFO(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0450A250",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_ZONE_DISPLAY_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, variant, struct* out 4 cells) -> bool via FUN_14450d6e0: second map of DAT_149e24e78 (+0x10/+0x18, groups 0x490, entries 0x48) then a 0x290-stride variant table, copies 0x20 bytes; scripts use it as the fallback of 0x6C86 with the same variant; ZONE is a placeholder noun for map 1 (it would rename 0xCD925ECB4523357F to _TRY_GET_LOCATION_ZONE_CATEGORY)"
}
```
