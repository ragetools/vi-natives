---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_VOLUME_AREA_WITH_FLAGS

```c
// 0xCE775B6F898FBB90
void _CLEAR_VOLUME_AREA_WITH_FLAGS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E83360",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_VOLUME_AREA_WITH_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, uint flags): FUN_145972bf0 decodes bit fields of the flags (bextr 0x10b, 0x20c, bit 22) into a request for FUN_145972c40; scripts pass volume handles with 19456, 0xb5c0583...; sits just before _CLEAR_VOLUME_AREA (_WITH_ sorts before the bare name)"
}
```
