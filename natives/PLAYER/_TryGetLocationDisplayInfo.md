---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_DISPLAY_INFO

```c
// 0x6C86541175C8A400
BOOL _TRY_GET_LOCATION_DISPLAY_INFO(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509C50",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_DISPLAY_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, variant, struct* out 3 cells) -> bool via FUN_14450dff0: map 0 of DAT_149e24e78, then a 0x210-stride sub-table hashed by variant, copies 0x18 bytes; scripts pass variant = _GET_CONTENT_LOCATION_STATE(loc), retry with variant 0, read text-label hashes from cell 1 (DOES_TEXT_LABEL_EXIST, _CREATE_LOCALIZED_TEXT) and fall back to 0xBA43 (the map-1 twin)"
}
```
