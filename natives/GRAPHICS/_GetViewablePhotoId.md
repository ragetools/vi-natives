---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _GET_VIEWABLE_PHOTO_ID

```c
// 0xC271766EB1B0A56E
int _GET_VIEWABLE_PHOTO_ID();
```

## Return value

## Research
```json
{
 "rva": "0x03C0CB40",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_VIEWABLE_PHOTO_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: 1428be5b0 returns the id of the first photo (list DAT_1478cce70, count DAT_1478cdb80) matching gallery flags 1428bf990(0) (current character); the caller uses it when != 0; sorts between 0xA41B and 0x52AB"
}
```
