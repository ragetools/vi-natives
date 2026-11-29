---
ns: MISC
confidence: rage.tools estimate low
---
## _MARK_CONTENT_LOCATION_GROUP_FLAG

```c
// 0x46CAAF7F04EBA75E
void _MARK_CONTENT_LOCATION_GROUP_FLAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD4C80",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_MARK_CONTENT_LOCATION_GROUP_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, bit) -> void: walks the 0x70-byte entries at DAT_149e250a4/a8 (content-location manager), first dword of *(+0x38) == hash, then sets bit in the bitset +0x50 (if +0x58); coastguardstealhelis sets bits 1, 4, 3, 6 of 0xE8E19F36; nothing clears; bracket after _LOAD_CAMERA_DATA_DICT"
}
```
