---
ns: MISC
confidence: rage.tools estimate low
---
## _DOES_LOCAL_PHOTO_EXIST

```c
// 0xE93AD17DEBD1246F
BOOL _DOES_LOCAL_PHOTO_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C077B0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_DOES_LOCAL_PHOTO_EXIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> bool: 1428bddd0 linear search of the id list DAT_1478cce70 (count 1478cdb80) owned by the 1428bd..1428c0 helpers that FB43 and 0x38CDAD58BEC805F2 (REQUEST_ bracket) also use; scripts drop list items whose id fails it; the photo reading rests on the nearby _GET_CURRENT_NUMBER_OF_LOCAL_PHOTOS and is unverified"
}
```
