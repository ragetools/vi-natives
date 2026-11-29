---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_CONTENT_LOCATION_DEFAULT_STATE

```c
// 0x33F3AD9A608AC56E
void _SET_CONTENT_LOCATION_DEFAULT_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6A60",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_CONTENT_LOCATION_DEFAULT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, value) -> DAT_149e25070 record byte +0x14 = value; scripts pass 7 or 8 by player character (lucia 0xD058819F -> 7) and 5 right after _SET_STATE_OF_CONTENT_LOCATION(loc, 7); placeholder noun; sorts before 0x4800 _SET_CONTENT_LOCATION_ENABLED"
}
```
