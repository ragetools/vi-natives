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
 "estimate_evidence": "Walks the 0x70-byte entries at DAT_149e250a8, first dword of *(+0x38) == hash, then sets bit flag in the bitset at +0x50 when +0x58 is set; coastguard script marks flags 1,4,3,6 of one group"
}
```
